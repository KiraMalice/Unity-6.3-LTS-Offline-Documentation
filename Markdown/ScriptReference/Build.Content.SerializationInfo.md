---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Content.SerializationInfo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Content.SerializationInfo.html"
source_sha256: eda41f54620cdf1a36c3726f82f879fecc6cc6e358f8229743a8ecb5f696a7c2
---

# SerializationInfo

class in
UnityEditor.Build.Content

## Declaration

```csharp

```

### Description

Container for holding object serialization order information for a build.

Note: this class and its members exist to provide low-level support for the **Scriptable Build Pipeline** package. This is intended for internal use only; use the [Scriptable Build Pipeline package](https://docs.unity3d.com/Packages/com.unity.scriptablebuildpipeline@latest/index.html) to implement a fully featured build pipeline. You can install this via the [Unity Package Manager](https://docs.unity3d.com/Packages/com.unity.package-manager-ui@latest/index.html).

### Properties

| Property | Description |
| --- | --- |
| [serializationIndex](Build.Content.SerializationInfo-serializationIndex.md) | Order in which the object will be serialized to disk. |
| [serializationObject](Build.Content.SerializationInfo-serializationObject.md) | Source object to be serialzied to disk. |

### Constructors

| Constructor | Description |
| --- | --- |
| [SerializationInfo](Build.Content.SerializationInfo-ctor.md) | Default constructor for an empty SerializationInfo. |
