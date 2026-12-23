---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ObjectChangeEventStream.GetCreateAssetObjectEvent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ObjectChangeEventStream.GetCreateAssetObjectEvent.html"
source_sha256: 6c34eb482f08456ae62a9b11b4f56a9a1da8f742039cd879fc52c5f1d87e8ce7
---

# [ObjectChangeEventStream](ObjectChangeEventStream.md).GetCreateAssetObjectEvent

## Declaration

```csharp
public void GetCreateAssetObjectEvent(int eventIdx,
out CreateAssetObjectEventArgs data);
```

### Parameters

| Parameter | Description |
| --- | --- |
| eventIdx | The index of the event to get the data for. |
| data | The data associated with the event. |

### Description

Retrieves the event data at the given index as a [CreateAssetObjectEventArgs](CreateAssetObjectEventArgs.md). Throws an exception if the event type requested does not match the event stored in the stream.
