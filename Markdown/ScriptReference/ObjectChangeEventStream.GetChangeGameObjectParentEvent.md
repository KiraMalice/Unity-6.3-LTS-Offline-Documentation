---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ObjectChangeEventStream.GetChangeGameObjectParentEvent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ObjectChangeEventStream.GetChangeGameObjectParentEvent.html"
source_sha256: 188cd1a6166e14d85cc0868e547a7eef566a3c74b84bc6aa4aded3d468d6e817
---

# [ObjectChangeEventStream](ObjectChangeEventStream.md).GetChangeGameObjectParentEvent

## Declaration

```csharp
public void GetChangeGameObjectParentEvent(int eventIdx,
out ChangeGameObjectParentEventArgs data);
```

### Parameters

| Parameter | Description |
| --- | --- |
| eventIdx | The index of the event to get the data for. |
| data | The data associated with the event. |

### Description

Retrieves the event data at the given index as a [ChangeGameObjectParentEventArgs](ChangeGameObjectParentEventArgs.md). Throws an exception if the event type requested does not match the event stored in the stream.
