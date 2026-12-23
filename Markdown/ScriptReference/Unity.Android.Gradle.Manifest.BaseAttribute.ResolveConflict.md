---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Android.Gradle.Manifest.BaseAttribute.ResolveConflict.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Android.Gradle.Manifest.BaseAttribute.ResolveConflict.html"
source_sha256: c286b93c078b3df248abace404be4e6894abd5467fb4e9f33e2ef8f69c55fa39
---

# [BaseAttribute](Unity.Android.Gradle.Manifest.BaseAttribute.md).ResolveConflict

## Declaration

```csharp
public void ResolveConflict();
```

### Description

Resolve a conflict if the attribute was already modified by another script.

If the attribute was not modified, the build will fail. This is to make sure that the method was used explicitly
for resolving an existing conflict.
