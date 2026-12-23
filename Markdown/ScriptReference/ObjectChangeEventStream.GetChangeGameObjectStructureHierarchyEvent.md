---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ObjectChangeEventStream.GetChangeGameObjectStructureHierarchyEvent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ObjectChangeEventStream.GetChangeGameObjectStructureHierarchyEvent.html"
source_sha256: d3902a8e0e9f2ed9f44be3ec46ad3b0a151177ce380f7ecb044e5b8420294953
---

# [ObjectChangeEventStream](ObjectChangeEventStream.md).GetChangeGameObjectStructureHierarchyEvent

## Declaration

```csharp
public void GetChangeGameObjectStructureHierarchyEvent(int eventIdx,
out ChangeGameObjectStructureHierarchyEventArgs data);
```

### Parameters

| Parameter | Description |
| --- | --- |
| eventIdx | The index of the event to get the data for. |
| data | The data associated with the event. |

### Description

Retrieves the event data at the given index as a [ChangeGameObjectStructureHierarchyEventArgs](ChangeGameObjectStructureHierarchyEventArgs.md). Throws an exception if the event type requested does not match the event stored in the stream.
