---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CustomPropertyDrawer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CustomPropertyDrawer.html"
source_sha256: c4f27bee46bbae4974e14aa7e771c25b3e81a09eae16d65282aa1fb92583782c
---

# CustomPropertyDrawer

class in
UnityEditor

## Declaration

```csharp

```

### Description

Tells a custom [PropertyDrawer](PropertyDrawer.md) or [DecoratorDrawer](DecoratorDrawer.md) which run-time [Serializable](Audio.IAudioGenerator.Serializable.md) class or [PropertyAttribute](PropertyAttribute.md) it's a drawer for.

When you make a custom [PropertyDrawer](PropertyDrawer.md) or [DecoratorDrawer](DecoratorDrawer.md), you need put this attribute on the drawer class.
If the drawer is for a [Serializable](Audio.IAudioGenerator.Serializable.md) class, then pass the type of the class to the CustomPropertyDrawer attribute (only valid for PropertyDrawers; not DecoratorDrawers).
If the drawer is for a [PropertyAttribute](PropertyAttribute.md), then pass the type of the PropertyAttribute to the CustomPropertyDrawer attribute.  
  
Additional resources: [PropertyDrawer](PropertyDrawer.md) class, [DecoratorDrawer](DecoratorDrawer.md) class.

### Constructors

| Constructor | Description |
| --- | --- |
| [CustomPropertyDrawer](CustomPropertyDrawer-ctor.md) | Tells a PropertyDrawer or DecoratorDrawer class which run-time class or attribute it's a drawer for. |
