---
name: event-driven-design
description: "Designs business events that let several parts of a system react independently, with clear contracts and delivery guarantees. Use when publishing events for other services or modules to consume, when deciding between an event and a direct call, when changing an event's fields without breaking consumers, when events arrive twice, out of order, or need replaying, or when the user asks to 'publish an event when an order is placed' or 'decouple these services'."
---

# Event-Driven Design

## Goal
Publish business facts that each consumer can process on its own, with a contract that says what they mean, how they can change, and what delivery does and doesn't guarantee.

## Why
The producer can't see who depends on an event, so a lost publish or a renamed field breaks other teams without an error at the source. Duplicates, reordering and replays are normal in event systems, and a consumer that wasn't told to expect them charges or ships twice.

## Event Design Patterns

| Rule | What to do and why |
|---|---|
| Decide whether it should be an event | Use one when the fact is already true and the producer doesn't need the outcome. Use a direct call when the caller needs an answer to continue, such as whether a payment was approved. Don't build request and reply out of events to avoid the call. |
| Name a business fact | Use the past tense, such as `OrderPlaced`, not a command such as `SendInvoice` or a row change such as `OrderRowUpdated`. Give each event one producer that owns its meaning, and list the known consumers. |
| Fix the identity once | Create the event ID when the fact is recorded, and keep it on every retry and replay. Include the event type, schema version, time it happened, and the ID and version of the thing it describes. |
| Publish only what was committed | Save the event in the same transaction as the change (an outbox), and have a relay publish it until the broker confirms. Publishing before the commit announces things that may not happen, and publishing after can lose the event in a crash. Build the outbox and relay as part of the change, even if it needs a new table or the existing code publishes directly. |
| Make each consumer safe to repeat | Record the event ID in the same transaction as its effect, per consumer, in durable storage, since memory is forgotten on a restart. For an effect outside the database, pass a key made from the event ID to the provider. Keep the IDs longer than events can be replayed, or use a permanent business key. |
| State the ordering scope | Promise order only per key, such as one order, and only if the relay, broker and consumer all keep it. Give each entity a rising version. If events carry the full state, skip older versions. If they carry changes, wait for the missing version or fetch the current state. |
| Evolve the schema compatibly | Add optional fields, and have consumers ignore ones they don't know. Don't rename, remove or change the meaning of a field in place. Publish a new version beside the old one until every consumer has moved. |
| Plan for replay | Old payloads come back as written, so keep code that reads every version still retained. Say which effects a replay repeats: rebuild data freely, but don't send old emails or charges again. |
| Isolate consumer failures | Give each consumer its own position or queue. Limit retries with growing delays, then move the event to a visible failed queue with an alert and a way to replay it. If order matters, hold later events for the same key too. |
| Share only what consumers need | Events are copied and kept. Leave out personal data that an ID could replace. |

Check the broker's documented defaults for delivery, ordering, retention and redelivery in the deployed version. State anything you couldn't verify.

Write the guarantees down with each event:

```
Event:      OrderPlaced v2       Producer: orders
Meaning:    the order was accepted and saved; payment may still fail
Identity:   event_id, the same on every retry and replay
Delivery:   at least once, usually within seconds, no upper limit promised
Ordering:   by order_version within one order_id; none across orders
Changes:    optional fields may be added; v1 published until billing moves
Retention:  30 days; consumers keep event IDs for 45
Consumers:  billing (key: event_id), fulfillment (key: order_id)
```

## Common Rationalizations
| Rationalization | Reality |
|---|---|
| "The broker delivers exactly once." | That ends at the broker. A consumer that crashes after its effect and before its acknowledgement gets the event again. |
| "We save, then publish on the next line." | A crash between the two lines loses the event, and nothing records that it's missing. |
| "All our consumers are updated, so drop the old version." | A replay delivers payloads written before the upgrade. |

## Red Flags
- An event published outside the transaction that made it true, with no outbox or equivalent.
- An event ID generated on each publish attempt, or a consumer whose protection from duplicates is missing or only in memory.
- A producer that waits for a consumer's event before it can answer its own caller.
- A contract that doesn't state the ordering scope, or a changed field with no plan for old payloads.
