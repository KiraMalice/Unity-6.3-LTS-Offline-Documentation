---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CustomPropertyDrawer-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CustomPropertyDrawer-ctor.html"
source_sha256: 93ebce3fd5cde0c680ae329e0eadd16ae5a82fe23bb41c7dfd70b92d2f1915fd
---

# CustomPropertyDrawer Constructor

## Declaration

```csharp
public CustomPropertyDrawer(Type type);
```

## Declaration

```csharp
public CustomPropertyDrawer(Type type,
bool useForChildren);
```

### Parameters

| Parameter | Description |
| --- | --- |
| type | If the drawer is for a custom [Serializable](Audio.IAudioGenerator.Serializable.md) class, the type should be that class. If the drawer is for script variables with a specific [PropertyAttribute](PropertyAttribute.md), the type should be that attribute. |
| useForChildren | If true, the drawer will be used for any children of the specified class unless they define their own drawer. |

### Description

Tells a PropertyDrawer or DecoratorDrawer class which run-time class or attribute it's a drawer for.

When you make a custom drawer, you need put this attribute on the drawer class.  
  
Additional resources: [PropertyDrawer](PropertyDrawer.md) class, [DecoratorDrawer](DecoratorDrawer.md) class.
