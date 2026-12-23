---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Content.SerializedLocation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Content.SerializedLocation.html"
source_sha256: cbd3854c648440ceb98eb485850e2822e21253a5e5b828082c7abba96ec0c54d
---

# SerializedLocation

struct in
UnityEditor.Build.Content

## Declaration

```csharp

```

### Description

Struct containing information about where an object was serialized.

Note: this class and its members exist to provide low-level support for the **Scriptable Build Pipeline** package. This is intended for internal use only; use the [Scriptable Build Pipeline package](https://docs.unity3d.com/Packages/com.unity.scriptablebuildpipeline@latest/index.html) to implement a fully featured build pipeline. You can install this via the [Unity Package Manager](https://docs.unity3d.com/Packages/com.unity.package-manager-ui@latest/index.html).

### Properties

| Property | Description |
| --- | --- |
| [fileName](Build.Content.SerializedLocation-fileName.md) | File path on disk where the object was serialized. |
| [offset](Build.Content.SerializedLocation-offset.md) | Byte offset for the start of the object's data. |
| [size](Build.Content.SerializedLocation-size.md) | Size of the object's data. |
