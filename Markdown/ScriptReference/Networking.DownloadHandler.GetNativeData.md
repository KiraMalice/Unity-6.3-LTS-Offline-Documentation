---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.DownloadHandler.GetNativeData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.DownloadHandler.GetNativeData.html"
source_sha256: 490bbac0ec5ece3b1f04dc2705c7ebb6c93c2a2e0d789fb014c74ac0be0704ad
---

# [DownloadHandler](Networking.DownloadHandler.md).GetNativeData

## Declaration

```csharp
protected NativeArray<byte> GetNativeData();
```

### Returns

**NativeArray<byte>**
NativeArray providing access to downloaded data.

### Description

Provides allocation-free access to the downloaded data as a NativeArray.

The data is owned by the download handler and memory is released when the download handler is disposed. The returned NativeArray is read-only.
