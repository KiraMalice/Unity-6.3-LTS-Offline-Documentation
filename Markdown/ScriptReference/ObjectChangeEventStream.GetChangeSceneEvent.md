---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ObjectChangeEventStream.GetChangeSceneEvent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ObjectChangeEventStream.GetChangeSceneEvent.html"
source_sha256: 726bf5a4b99b8b29c2921bf2c4ea9e18410ebdcd4d78ee49a1bdca6d2d5cec52
---

# [ObjectChangeEventStream](ObjectChangeEventStream.md).GetChangeSceneEvent

## Declaration

```csharp
public void GetChangeSceneEvent(int eventIdx,
out ChangeSceneEventArgs data);
```

### Parameters

| Parameter | Description |
| --- | --- |
| eventIdx | The index of the event to get the data for. |

### Description

Retrieves the event data at the given index as a [ChangeSceneEventArgs](ChangeSceneEventArgs.md). Throws an exception if the event type requested does not match the event stored in the stream.
