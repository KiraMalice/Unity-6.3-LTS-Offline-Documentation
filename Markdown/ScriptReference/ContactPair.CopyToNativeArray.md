---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ContactPair.CopyToNativeArray.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ContactPair.CopyToNativeArray.html"
source_sha256: 420c58d855364b80233515d8f0e1e48f6a66670cbe00097fcd4cdac8ac4add03
---

# [ContactPair](ContactPair.md).CopyToNativeArray

## Declaration

```csharp
public void CopyToNativeArray(NativeArray<ContactPairPoint> buffer);
```

### Parameters

| Parameter | Description |
| --- | --- |
| buffer | A native buffer that will be filled with [ContactPairPoint](ContactPairPoint.md) data. |

### Description

Copies the internal [ContactPairPoint](ContactPairPoint.md) buffer to the provided `buffer`.
