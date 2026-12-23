---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetBundleUnloadOperation.WaitForCompletion.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetBundleUnloadOperation.WaitForCompletion.html"
source_sha256: 2e5cfe92de7e530b5452b6a4cbad60a869bedbe7713bee447786c73031d0a467
---

# [AssetBundleUnloadOperation](AssetBundleUnloadOperation.md).WaitForCompletion

## Declaration

```csharp
public void WaitForCompletion();
```

### Description

Synchronously waits for the operation to complete.

Call this function if you need to wait on the main thread until the [AssetBundleUnloadOperation](AssetBundleUnloadOperation.md) completes. When you call `WaitForCompletion`, the Unity runtime also waits for all other pending asynchronous operations to complete.
