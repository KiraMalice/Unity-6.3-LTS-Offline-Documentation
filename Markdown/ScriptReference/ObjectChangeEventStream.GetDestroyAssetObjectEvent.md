---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ObjectChangeEventStream.GetDestroyAssetObjectEvent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ObjectChangeEventStream.GetDestroyAssetObjectEvent.html"
source_sha256: 7a2bb9591bb4c270ebb5036579c7afd6eaa078f32cc444206292e4d6b4fab7cc
---

# [ObjectChangeEventStream](ObjectChangeEventStream.md).GetDestroyAssetObjectEvent

## Declaration

```csharp
public void GetDestroyAssetObjectEvent(int eventIdx,
out DestroyAssetObjectEventArgs data);
```

### Parameters

| Parameter | Description |
| --- | --- |
| eventIdx | The index of the event to get the data for. |
| data | The data associated with the event. |

### Description

Retrieves the event data at the given index as a [DestroyAssetObjectEventArgs](DestroyAssetObjectEventArgs.md). Throws an exception if the event type requested does not match the event stored in the stream.
