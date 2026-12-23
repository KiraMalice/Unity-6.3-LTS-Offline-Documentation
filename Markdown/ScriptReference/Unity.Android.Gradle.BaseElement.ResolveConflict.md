---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Android.Gradle.BaseElement.ResolveConflict.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Android.Gradle.BaseElement.ResolveConflict.html"
source_sha256: 8dbf4366d5ca5221c9e9acfc35fcd836932fd60209fb9d6e0fa932c0698631a6
---

# [BaseElement](Unity.Android.Gradle.BaseElement.md).ResolveConflict

## Declaration

```csharp
public void ResolveConflict();
```

### Description

Resolve a conflict if another script has already modified the element.

If you call this method and the element was not modified, the build will fail. This is to make sure that you call this method explicitly
to resolve an existing conflict.
