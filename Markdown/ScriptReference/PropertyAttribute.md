---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PropertyAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PropertyAttribute.html"
source_sha256: 51b448569b643ddce476aae5bfd9b11c91e061d09a356f12b8ace814b59213c6
---

# PropertyAttribute

class in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Base class to derive custom property attributes from. Use this to create custom attributes for script variables.

A custom attributes can be hooked up with a custom [PropertyDrawer](PropertyDrawer.md) class to control how a script variable with that attribute is shown in the Inspector.  
  
Additional resources: [PropertyDrawer](PropertyDrawer.md) class.

### Properties

| Property | Description |
| --- | --- |
| [applyToCollection](PropertyAttribute-applyToCollection.md) | Makes attribute affect collections instead of their items. |
| [order](PropertyAttribute-order.md) | Optional field to specify the order that multiple DecorationDrawers should be drawn in. |
