---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Content.AssetLoadInfo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Content.AssetLoadInfo.html"
source_sha256: d94fc6cba58564615c24c405957225e82768b55c0b042d7df76313dfff363467
---

# AssetLoadInfo

class in
UnityEditor.Build.Content

## Declaration

```csharp

```

### Description

Container for holding preload information for a given serialized Asset.

Note: this class and its members exist to provide low-level support for the **Scriptable Build Pipeline** package. This is intended for internal use only; use the [Scriptable Build Pipeline package](https://docs.unity3d.com/Packages/com.unity.scriptablebuildpipeline@latest/index.html) to implement a fully featured build pipeline. You can install this via the [Unity Package Manager](https://docs.unity3d.com/Packages/com.unity.package-manager-ui@latest/index.html).

### Properties

| Property | Description |
| --- | --- |
| [address](Build.Content.AssetLoadInfo-address.md) | Friendly name used to load the built asset. |
| [asset](Build.Content.AssetLoadInfo-asset.md) | GUID for the given asset. |
| [includedObjects](Build.Content.AssetLoadInfo-includedObjects.md) | List of objects that an asset contains in its source file. |
| [referencedObjects](Build.Content.AssetLoadInfo-referencedObjects.md) | List of objects that an asset references. |

### Constructors

| Constructor | Description |
| --- | --- |
| [AssetLoadInfo](Build.Content.AssetLoadInfo-ctor.md) | Default constructor for an empty AssetLoadInfo. |
