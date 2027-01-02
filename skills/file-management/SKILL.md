---
name: file-management
description: "Builds file upload, storage, replacement, download, and deletion so files stay private to the right people and in step with their records. Use when adding or changing attachments, avatars, or document storage, when replacing a file loses the old one, when uploads are cut off or leave orphaned files, when download links expose private files, or when the user asks to 'let users upload files' or 'store attachments'."
---

# File Management

## Goal
Give every stored file a known owner and a matching record, so the right people can always get it, nobody else can, and a failure at any point loses nothing.

## Why
File storage and the database can't commit together. Without a plan for that, a failed replacement destroys the only good copy, records point at missing files, and abandoned uploads pile up. A guessable or permanent link also exposes private files without any error.

## File Management Patterns

| Rule | What to do and why |
|---|---|
| Limit size while receiving | Stop reading at the limit, and don't trust the declared length. Set limits for the file, the request and the user's total storage, and check for lower limits in the proxy, framework and storage service. |
| Validate the content | Allow only the types the feature needs, checked from the file's bytes, not its name or declared type. Reject empty and truncated files. |
| Generate the storage key | Use a random, unique key and never reuse one. Keep the original name only as metadata, and escape it when showing it or sending it in a download header. |
| Check access on every operation | Look up the file's record, then check that this user may read, replace or delete it, including previews and thumbnails. An unguessable key is not access control. |
| Keep storage private | Serve through the application, or through a signed link created after the access check and expiring within minutes. Send a fixed content type that stops the browser from running the file. |
| Verify direct-to-storage uploads | Limit the signed upload to one key, size and short lifetime. Then check the stored object's size and content on the server before marking it ready. |
| Record the upload before storing it | Save a pending record with the owner and key, store the file, verify it, then mark it ready, and show only ready files. An interrupted upload then leaves a record to resume or clean up. Do the same for the new file in a replacement, adding a table or column if there is none. Deleting in an error handler isn't enough, because a crash skips it. |
| Replace by switching, not overwriting | Store the new file under a new key, then point the record at it with an update that checks the old key is still current. Delete the old file only after that commits. If any step fails, the old file stays in use and the new one is cleaned up. |
| Delete the record first | Mark it deleted so access ends at once, then remove the object, its thumbnails and other copies in a step that retries. Keep an object that another record still uses. |
| Clean up only confirmed orphans | An orphan has no record, or only a pending or deleted one, and is older than the longest possible upload. Check both again just before deleting, expire a pending record first so a late upload can't finish with a deleted file, and count a failed lookup as in use. Log each key, and run it first in a list-only mode. Build this job and the table it reads as part of the change, even if the request names only an upload or replace function. |
| Test the failures | Fail the record update during a replacement, cut off an upload, replace the same file twice at once, and request, replace and delete it from another account. |

Example in Python, replacing a file:

```python
def replace(user, file_id, upload):
    record = files.get_for_owner(file_id, user.id)     # refuses other accounts
    data, new_key = validated(upload), random_key()
    with db.transaction():                             # commits before the file is stored,
        unsettled.add(new_key, user.id, "uploading")   # so a crash leaves a record
    storage.put(new_key, data)
    with db.transaction():
        # Updates only if the key is unchanged; otherwise raises, and the old file stays.
        files.switch_key(record.id, old=record.key, new=new_key)
        unsettled.remove(new_key)                      # raises if cleanup already expired it
        unsettled.add(record.key, user.id, "deleting") # the cleanup job reads this table
```

## Common Rationalizations
| Rationalization | Reality |
|---|---|
| "Overwriting the same key is simpler." | If the upload is cut off or the record update fails, the good copy is already gone. |
| "Nobody can guess the URL." | Links get forwarded, logged and cached. Check access each time. |
| "Storage is cheap, so leave the orphans." | They can be private files that their owner believes are deleted. |

## Red Flags
- A storage key built from the user's file name, or a public bucket holding private files.
- A download, preview or delete path that never checks who may use the file.
- An old file deleted or overwritten before the record points to the new one.
- A cleanup job that deletes by age alone, or that treats a failed lookup as 'not found'.
