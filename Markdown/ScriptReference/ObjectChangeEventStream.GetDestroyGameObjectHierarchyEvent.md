---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ObjectChangeEventStream.GetDestroyGameObjectHierarchyEvent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ObjectChangeEventStream.GetDestroyGameObjectHierarchyEvent.html"
source_sha256: 6f3531e62bfd86ad510b47baa9946dcd5df1a8b97ac0e21682399435b172ec2b
---

# [ObjectChangeEventStream](ObjectChangeEventStream.md).GetDestroyGameObjectHierarchyEvent

## Declaration

```csharp
public void GetDestroyGameObjectHierarchyEvent(int eventIdx,
out DestroyGameObjectHierarchyEventArgs data);
```

### Parameters

| Parameter | Description |
| --- | --- |
| eventIdx | The index of the event to get the data for. |
| data | The data associated with the event. |

### Description

Retrieves the event data at the given index as a [DestroyGameObjectHierarchyEventArgs](DestroyGameObjectHierarchyEventArgs.md). Throws an exception if the event type requested does not match the event stored in the stream.
