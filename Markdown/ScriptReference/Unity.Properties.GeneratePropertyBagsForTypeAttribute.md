---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.GeneratePropertyBagsForTypeAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.GeneratePropertyBagsForTypeAttribute.html"
source_sha256: 687283c7bc0017b321ba66b35a41ad3801a667403baf6630d214a2eea42d2172
---

# GeneratePropertyBagsForTypeAttribute

class in
Unity.Properties

/

Implemented in:[UnityEngine.PropertiesModule](UnityEngine.PropertiesModule.md)

## Declaration

```csharp

```

### Description

Use this attribute to have the source generator generate a property bag for a given type.
This attribute works for the specified type ONLY, it does NOT include derived types.

If you need to generate property bags for types implementing a specific interface use [GeneratePropertyBagsForTypesQualifiedWithAttribute](Unity.Properties.GeneratePropertyBagsForTypesQualifiedWithAttribute.md).

### Properties

| Property | Description |
| --- | --- |
| [Type](Unity.Properties.GeneratePropertyBagsForTypeAttribute.Type.md) | The type to generate a property bag for. |

### Constructors

| Constructor | Description |
| --- | --- |
| [GeneratePropertyBagsForTypeAttribute](Unity.Properties.GeneratePropertyBagsForTypeAttribute-ctor.md) | Initializes a new instance of the GeneratePropertyBagsForTypeAttribute attribute. |
