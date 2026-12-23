---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ObjectChangeEventStream.GetChangeGameObjectOrComponentPropertiesEvent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ObjectChangeEventStream.GetChangeGameObjectOrComponentPropertiesEvent.html"
source_sha256: 15652724f5cd171943fa7228dfd44efdc2379fac85a0d6775c67ac8bda2b960a
---

# [ObjectChangeEventStream](ObjectChangeEventStream.md).GetChangeGameObjectOrComponentPropertiesEvent

## Declaration

```csharp
public void GetChangeGameObjectOrComponentPropertiesEvent(int eventIdx,
out ChangeGameObjectOrComponentPropertiesEventArgs data);
```

### Parameters

| Parameter | Description |
| --- | --- |
| eventIdx | The index of the event to get the data for. |
| data | The data associated with the event. |

### Description

Retrieves the event data at the given index as a [ChangeAssetObjectPropertiesEventArgs](ChangeAssetObjectPropertiesEventArgs.md). Throws an exception if the event type requested does not match the event stored in the stream.
