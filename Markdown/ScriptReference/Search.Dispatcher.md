---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.Dispatcher.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.Dispatcher.html"
source_sha256: 06bebe74591c227116be9eaef4b3ea9d107e03c0603c69c002b89ce37dbc6291
---

# Dispatcher

class in
UnityEditor.Search

## Declaration

```csharp

```

### Description

The search dispatcher is used to synchronize events from the search provider threads and the main UI threads.

### Static Methods

| Method | Description |
| --- | --- |
| [CallDelayed](Search.Dispatcher.CallDelayed.md) | Register a callback to be executed later in the main thread. |
| [Enqueue](Search.Dispatcher.Enqueue.md) | This function can be used in a thread to enqueue an action that will be executed later in the main thread. |
| [ProcessOne](Search.Dispatcher.ProcessOne.md) | This function can called in the main thread to force the execution of one enqueued action. |
