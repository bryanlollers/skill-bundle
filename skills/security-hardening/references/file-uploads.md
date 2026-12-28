# File Upload Reference

No single check makes an upload safe. Use all the layers that apply.

Docs: [OWASP File Upload](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html)

## Accepting a file

- Allow only the extensions the feature needs. Blocklists always miss something.
- Don't trust the `Content-Type` header, because the client sets it. Check the file's actual content too, but not as the only check, since one file can be valid as two types.
- Limit the size while streaming, before the whole file is in memory or on disk. Limit the number of files and the storage per user as well.
- Require login and an access check before accepting the upload.

## Storing it

- Generate the stored name yourself, such as a UUID plus the allowed extension. Keep the original name only as data, and escape it when it's shown. Never build a path from it.
- Store files in object storage or outside the web root, where nothing can execute them. Keep buckets private.
- With presigned upload URLs, the file skips your server's checks. Fix the key, size and type in the signature, keep the expiry short, and treat the file as unverified until a job has checked it.

## Processing it

- **Images:** decode and save again in an allowed format, which also removes metadata such as GPS location. Limit the pixel dimensions before decoding, because a tiny file can expand to gigabytes.
- **Archives:** limit the total extracted size, the number of files and the nesting depth. Count the bytes actually written, not the sizes the archive claims. Reject absolute paths, `..` and links, or an entry can overwrite files outside the target folder.
- **SVG, XML and Office files:** SVG can contain scripts. Convert it to a bitmap or sanitize it with a maintained library. Turn off external entities in every XML parser.
- **Converters** such as image, video and PDF tools have frequent vulnerabilities. Run them sandboxed, without network access or secrets, and with time and memory limits.
- Scan files for malware when other users will download them.

## Serving it

Serve user files from a separate domain with no session cookies, so a malicious file can't act on the app's origin. For anything that doesn't need to display inline:

```http
Content-Type: application/octet-stream
Content-Disposition: attachment; filename="report.pdf"
X-Content-Type-Options: nosniff
```

- Check access on every download. A URL that's hard to guess isn't access control.
- Build the `filename` with a library or strip quotes and line breaks, since the original name is user input.

## Tests worth writing

- A script renamed to `.jpg`, and a double extension such as `photo.php.jpg`
- A name containing `../`
- A file over the size limit with a false `Content-Length`
- An image with huge dimensions, and an archive that expands far beyond its size
- Another user's file ID on the download endpoint
