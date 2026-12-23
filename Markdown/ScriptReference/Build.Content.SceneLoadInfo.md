---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Content.SceneLoadInfo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Content.SceneLoadInfo.html"
source_sha256: e47d1f8d2923ac394889498134e77182920e71073b8d7f19a4ba4b38191315f7
---

# SceneLoadInfo

class in
UnityEditor.Build.Content

## Declaration

```csharp

```

### Description

Container for holding preload information for a given serialized Scene in an AssetBundle.

Note: this class and its members exist to provide low-level support for the **Scriptable Build Pipeline** package. This is intended for internal use only; use the [Scriptable Build Pipeline package](https://docs.unity3d.com/Packages/com.unity.scriptablebuildpipeline@latest/index.html) to implement a fully featured build pipeline. You can install this via the [Unity Package Manager](https://docs.unity3d.com/Packages/com.unity.package-manager-ui@latest/index.html).

### Properties

| Property | Description |
| --- | --- |
| [address](Build.Content.SceneLoadInfo-address.md) | Friendly name used to load the built Scene from an asset bundle. |
| [asset](Build.Content.SceneLoadInfo-asset.md) | GUID for the given Scene. |
| [internalName](Build.Content.SceneLoadInfo-internalName.md) | Internal name used to load the built Scene from an asset bundle. |

### Constructors

| Constructor | Description |
| --- | --- |
| [SceneLoadInfo](Build.Content.SceneLoadInfo-ctor.md) | Default constructor for an empty SceneLoadInfo. |
