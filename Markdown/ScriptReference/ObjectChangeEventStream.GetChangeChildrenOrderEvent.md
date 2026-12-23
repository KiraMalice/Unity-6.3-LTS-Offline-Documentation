---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ObjectChangeEventStream.GetChangeChildrenOrderEvent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ObjectChangeEventStream.GetChangeChildrenOrderEvent.html"
source_sha256: 4e57deefa3858bb8c3fbbd9b6ab4b39f1fa7616a715ad66b89d599b1ffb3b4d4
---

# [ObjectChangeEventStream](ObjectChangeEventStream.md).GetChangeChildrenOrderEvent

## Declaration

```csharp
public void GetChangeChildrenOrderEvent(int eventIdx,
out ChangeChildrenOrderEventArgs data);
```

### Parameters

| Parameter | Description |
| --- | --- |
| eventIdx | The index of the event to get the data for. |
| data | The data associated with the event. |

### Description

Retrieves the event data at the given index as a [ChangeChildrenOrderEventArgs](ChangeChildrenOrderEventArgs.md). Throws an exception if the event type requested does not match the event stored in the stream.
