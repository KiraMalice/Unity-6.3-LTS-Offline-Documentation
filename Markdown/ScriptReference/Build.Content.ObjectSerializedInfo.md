---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Content.ObjectSerializedInfo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Content.ObjectSerializedInfo.html"
source_sha256: 0e710ad83c7c9f914f90acc9fdf195f354400100fad292a74ab5fb2e2a51d343
---

# ObjectSerializedInfo

struct in
UnityEditor.Build.Content

## Declaration

```csharp

```

### Description

Struct containing details about how an object was serialized.

Note: this struct and its members exist to provide low-level support for the **Scriptable Build Pipeline** package. This is intended for internal use only; use the [Scriptable Build Pipeline package](https://docs.unity3d.com/Packages/com.unity.scriptablebuildpipeline@latest/index.html) to implement a fully featured build pipeline. You can install this via the [Unity Package Manager](https://docs.unity3d.com/Packages/com.unity.package-manager-ui@latest/index.html).

### Properties

| Property | Description |
| --- | --- |
| [header](Build.Content.ObjectSerializedInfo-header.md) | Serialized object header information. |
| [rawData](Build.Content.ObjectSerializedInfo-rawData.md) | Raw byte data of the object if it was serialized seperately from the header. |
| [serializedObject](Build.Content.ObjectSerializedInfo-serializedObject.md) | Object that was serialized. |
