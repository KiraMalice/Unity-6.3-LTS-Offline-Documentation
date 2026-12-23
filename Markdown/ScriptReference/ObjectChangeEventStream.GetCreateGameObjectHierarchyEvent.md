---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ObjectChangeEventStream.GetCreateGameObjectHierarchyEvent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ObjectChangeEventStream.GetCreateGameObjectHierarchyEvent.html"
source_sha256: 71863c3bdbb1a1429add6b8095f75cac775f09fef738ba01bdbc2f3805724e62
---

# [ObjectChangeEventStream](ObjectChangeEventStream.md).GetCreateGameObjectHierarchyEvent

## Declaration

```csharp
public void GetCreateGameObjectHierarchyEvent(int eventIdx,
out CreateGameObjectHierarchyEventArgs data);
```

### Parameters

| Parameter | Description |
| --- | --- |
| eventIdx | The index of the event to get the data for. |
| data | The data associated with the event. |

### Description

Retrieves the event data at the given index as a [CreateGameObjectHierarchyEventArgs](CreateGameObjectHierarchyEventArgs.md). Throws an exception if the event type requested does not match the event stored in the stream.
