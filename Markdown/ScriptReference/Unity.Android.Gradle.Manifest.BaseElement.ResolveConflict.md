---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Android.Gradle.Manifest.BaseElement.ResolveConflict.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Android.Gradle.Manifest.BaseElement.ResolveConflict.html"
source_sha256: d32719289e6db3465fecf26282b787c279a4e30428dffd1c4aebfc6b8588a4e3
---

# [BaseElement](Unity.Android.Gradle.Manifest.BaseElement.md).ResolveConflict

## Declaration

```csharp
public void ResolveConflict();
```

### Description

Resolve a conflict if element was already modified by another script.

If element was not modified, the build will fail. This is to make sure that the method was used explicitly
for resolving an existing conflict.
