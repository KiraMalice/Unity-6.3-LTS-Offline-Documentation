---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Content.WriteCommand.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Content.WriteCommand.html"
source_sha256: 19b6084b9e52149258a229a9392e01abe29a15bccdc5a873c2260a35ec6ed96e
---

# WriteCommand

class in
UnityEditor.Build.Content

## Declaration

```csharp

```

### Description

Container for holding information about a serialized file to be written.

Note: this class and its members exist to provide low-level support for the **Scriptable Build Pipeline** package. This is intended for internal use only; use the [Scriptable Build Pipeline package](https://docs.unity3d.com/Packages/com.unity.scriptablebuildpipeline@latest/index.html) to implement a fully featured build pipeline. You can install this via the [Unity Package Manager](https://docs.unity3d.com/Packages/com.unity.package-manager-ui@latest/index.html).

### Properties

| Property | Description |
| --- | --- |
| [fileName](Build.Content.WriteCommand-fileName.md) | Final file name on disk of the serialized file. |
| [internalName](Build.Content.WriteCommand-internalName.md) | Internal name used by the loading system for a serialized file. |
| [serializeObjects](Build.Content.WriteCommand-serializeObjects.md) | List of objects and their order contained inside a serialized file. |

### Constructors

| Constructor | Description |
| --- | --- |
| [WriteCommand](Build.Content.WriteCommand-ctor.md) | Default constructor for an empty WriteCommand. |
