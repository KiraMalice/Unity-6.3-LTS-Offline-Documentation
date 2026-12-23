---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Content.BuildUsageTagGlobal.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Content.BuildUsageTagGlobal.html"
source_sha256: d7c9af7bd0d1869364b6e23d22de43e61a15ea1cfcc18c3011bd891ff4c9c1e9
---

# BuildUsageTagGlobal

struct in
UnityEditor.Build.Content

## Declaration

```csharp

```

### Description

Container for holding information about lighting information being used in a build.

This struct helps ensure the correct Shared Variants and Mesh Channels are included in the build correctly.  
  
Note: this struct and its members exist to provide low-level support for the **Scriptable Build Pipeline** package. This is intended for internal use only; use the [Scriptable Build Pipeline package](https://docs.unity3d.com/Packages/com.unity.scriptablebuildpipeline@latest/index.html) to implement a fully featured build pipeline. You can install this via the [Unity Package Manager](https://docs.unity3d.com/Packages/com.unity.package-manager-ui@latest/index.html).

### Operators

| Operator | Description |
| --- | --- |
| [operator |=](Build.Content.BuildUsageTagGlobal-operator_bitwiseor.md) | Combines the usage data from another BuildUsageTagGlobal with this BuildUsageTagGlobal. |
