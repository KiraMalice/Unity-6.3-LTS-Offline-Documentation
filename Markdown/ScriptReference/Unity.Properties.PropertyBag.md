---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.PropertyBag.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.PropertyBag.html"
source_sha256: cfa5327525bbd27a6e6bb67fd7e924d1be79e7dc61b40ce33f7ab360096d08bd
---

# PropertyBag

class in
Unity.Properties

/

Implemented in:[UnityEngine.PropertiesModule](UnityEngine.PropertiesModule.md)

## Declaration

```csharp

```

### Description

The [PropertyBag](Unity.Properties.PropertyBag.md) class provides access to registered property bag instances.

### Static Methods

| Method | Description |
| --- | --- |
| [AcceptWithSpecializedVisitor](Unity.Properties.PropertyBag.AcceptWithSpecializedVisitor.md) | Accepts visitation for the given property bag and tries to invoke the most specialized visitor first. |
| [Exists](Unity.Properties.PropertyBag.Exists.md) | Returns true if a property bag exists for the given type. |
| [GetAllTypesWithAPropertyBag](Unity.Properties.PropertyBag.GetAllTypesWithAPropertyBag.md) | Returns all the System.Type that have a registered property bag. |
| [GetPropertyBag](Unity.Properties.PropertyBag.GetPropertyBag.md) | Gets an interface to the PropertyBag\_1 for the given type. |
| [Register](Unity.Properties.PropertyBag.Register.md) | Registers a strongly typed PropertyBag\_1 for a type. |
| [RegisterArray](Unity.Properties.PropertyBag.RegisterArray.md) | Creates and registers a IPropertyBag\_1 for a built in array type. |
| [RegisterDictionary](Unity.Properties.PropertyBag.RegisterDictionary.md) | Creates and registers a IPropertyBag\_1 for a Dictionary\_2 type. |
| [RegisterHashSet](Unity.Properties.PropertyBag.RegisterHashSet.md) | Creates and registers a IPropertyBag\_1 for a HashSet\_1 type. |
| [RegisterIDictionary](Unity.Properties.PropertyBag.RegisterIDictionary.md) | Creates and registers a IPropertyBag\_1 for the specified IDictionary\_2 type. |
| [RegisterIList](Unity.Properties.PropertyBag.RegisterIList.md) | Creates and registers a IPropertyBag\_1 for the specified IList\_1 type. |
| [RegisterISet](Unity.Properties.PropertyBag.RegisterISet.md) | Creates and registers a IPropertyBag\_1 for the specified ISet\_1 type. |
| [RegisterList](Unity.Properties.PropertyBag.RegisterList.md) | Creates and registers a IPropertyBag\_1 for a List\_1 type. |
| [TryGetPropertyBagForValue](Unity.Properties.PropertyBag.TryGetPropertyBagForValue.md) | Gets a property bag for the concrete type of the given value. |
