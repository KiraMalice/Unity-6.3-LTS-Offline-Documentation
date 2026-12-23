---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.GenericBinding.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.GenericBinding.html"
source_sha256: 6f5f1b86abd921121ef89a9aab43b8355871a33e92b12bb35fafb889b4d5821b
---

# GenericBinding

struct in
UnityEngine.Animations

/

Implemented in:[UnityEngine.AnimationModule](UnityEngine.AnimationModule.md)

## Declaration

```csharp

```

### Description

Defines an animatable property on a Unity Component.

[GenericBinding](Animations.GenericBinding.md) and [BoundProperty](Animations.BoundProperty.md) are classes for animating properties on objects in a completely generic way.  
  
See also [GenericBindingUtility](Animations.GenericBindingUtility.md).

### Properties

| Property | Description |
| --- | --- |
| [customTypeID](Animations.GenericBinding-customTypeID.md) | The internal ID for custom animation bindings. |
| [isDiscrete](Animations.GenericBinding-isDiscrete.md) | This property is true when the GenericBinding target is an animatable public integer. |
| [isObjectReference](Animations.GenericBinding-isObjectReference.md) | This property is True when this GenericBinding target is an animatable Unity object reference, such as a sprite. |
| [isSerializeReference](Animations.GenericBinding-isSerializeReference.md) | This property is True when this GenericBinding target is a serialized reference property. |
| [propertyNameHash](Animations.GenericBinding-propertyNameHash.md) | Hash ID that represents the name of the property. |
| [scriptEntityId](Animations.GenericBinding-scriptEntityId.md) | The EntityId of the script. |
| [transformPathHash](Animations.GenericBinding-transformPathHash.md) | Hash ID that represents the transform path. Use this property to locate the component in the transform hierarchy. |
| [typeID](Animations.GenericBinding-typeID.md) | The Unity component type ID. |
