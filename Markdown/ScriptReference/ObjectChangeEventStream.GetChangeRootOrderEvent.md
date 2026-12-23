---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ObjectChangeEventStream.GetChangeRootOrderEvent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ObjectChangeEventStream.GetChangeRootOrderEvent.html"
source_sha256: 78cff0c976723ff70119681f7a0ffe4bd2a8427f5b81a6fb71bb9217c082551c
---

# [ObjectChangeEventStream](ObjectChangeEventStream.md).GetChangeRootOrderEvent

## Declaration

```csharp
public void GetChangeRootOrderEvent(int eventIdx,
out ChangeRootOrderEventArgs data);
```

### Parameters

| Parameter | Description |
| --- | --- |
| eventIdx | The index of the event to get the data for. |
| data | The data associated with the event. |

### Description

Retrieves the event data at the given index as a [ChangeRootOrderEventArgs](ChangeRootOrderEventArgs.md). Throws an exception if the event type requested does not match the event stored in the stream.
