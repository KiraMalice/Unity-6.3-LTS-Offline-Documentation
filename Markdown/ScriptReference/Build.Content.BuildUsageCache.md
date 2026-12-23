---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Content.BuildUsageCache.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Content.BuildUsageCache.html"
source_sha256: 6b607a1da1cb5a5a1d2820118d119288994ce50c6542189b7df7074add2e15a4
---

# BuildUsageCache

class in
UnityEditor.Build.Content

## Declaration

```csharp

```

### Description

Caching object for the Scriptable Build Pipeline.

This class helps improve performance when calling the [ContentBuildInterface.CalculateBuildUsageTags](Build.Content.ContentBuildInterface.CalculateBuildUsageTags.md) api multiple times.  
  
Note: this class and its members exist to provide low-level support for the **Scriptable Build Pipeline** package. This is intended for internal use only; use the [Scriptable Build Pipeline package](https://docs.unity3d.com/Packages/com.unity.scriptablebuildpipeline@latest/index.html) to implement a fully featured build pipeline. You can install this via the [Unity Package Manager](https://docs.unity3d.com/Packages/com.unity.package-manager-ui@latest/index.html).

### Constructors

| Constructor | Description |
| --- | --- |
| [BuildUsageCache](Build.Content.BuildUsageCache-ctor.md) | Default contructor. |

### Public Methods

| Method | Description |
| --- | --- |
| [Dispose](Build.Content.BuildUsageCache.Dispose.md) | Dispose the BuildUsageCache destroying all internal state. |
