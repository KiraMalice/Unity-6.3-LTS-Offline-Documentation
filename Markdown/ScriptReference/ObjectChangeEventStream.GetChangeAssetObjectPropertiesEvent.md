---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ObjectChangeEventStream.GetChangeAssetObjectPropertiesEvent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ObjectChangeEventStream.GetChangeAssetObjectPropertiesEvent.html"
source_sha256: f7e98e24556c4b75f3e61e17eaf04d341e58b17988c91430b7471905afc21632
---

# [ObjectChangeEventStream](ObjectChangeEventStream.md).GetChangeAssetObjectPropertiesEvent

## Declaration

```csharp
public void GetChangeAssetObjectPropertiesEvent(int eventIdx,
out ChangeAssetObjectPropertiesEventArgs data);
```

### Parameters

| Parameter | Description |
| --- | --- |
| eventIdx | The index of the event to get the data for. |
| data | The data associated with the event. |

### Description

Retrieves the event data at the given index as a [ChangeAssetObjectPropertiesEventArgs](ChangeAssetObjectPropertiesEventArgs.md). Throws an exception if the event type requested does not match the event stored in the stream.
