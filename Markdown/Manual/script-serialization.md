---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/script-serialization.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/script-serialization.html"
source_sha256: d50fde2bf59e9391aa4aac84e4eaa61161cf0bd058cbe971b8eea35432a75de8
---

# Script serialization

**Serialization** is the automatic process of transforming data structures or GameObject states into a format that Unity can store and reconstruct later.

How you organize data in your Unity project affects how Unity serializes that data, which can have a significant impact on the performance of your project. This page outlines serialization in Unity and how to optimize your project for it.

| **Topic** | **Description** |
| --- | --- |
| [Serialization rules](script-serialization-rules.md) | Conditions that determine whether fields in your scripts are serialized. |
| [Custom serialization](script-serialization-custom-serialization.md) | How to serialize additional items not supported by Unity’s serializer. |
| [How Unity uses serialization](script-serialization-how-unity-uses.md) | More details about how serialization works in Unity. |
| [JSON Serialization](json-serialization.md) | Convert Unity objects to and from JSON format using the JsonUtility class. |
| [Serialization best practices](script-serialization-best-practices.md) | Best practices for serialization. |

## Additional resources

- [Script compilation](script-compilation.md)
- [Scripting back ends](scripting-backends.md)
- [Code reload in the Editor](code-reloading-editor.md)
