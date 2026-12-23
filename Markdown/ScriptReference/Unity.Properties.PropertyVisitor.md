---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.PropertyVisitor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.PropertyVisitor.html"
source_sha256: 2193b0b57e2a07c01eea3cf663ffa143a63fb3b92e6832a865536b00011fe3c8
---

# PropertyVisitor

class in
Unity.Properties

/

Implemented in:[UnityEngine.PropertiesModule](UnityEngine.PropertiesModule.md)

  

Implements interfaces:[ICollectionPropertyVisitor](Unity.Properties.ICollectionPropertyVisitor.md), [IDictionaryPropertyBagVisitor](Unity.Properties.IDictionaryPropertyBagVisitor.md), [IDictionaryPropertyVisitor](Unity.Properties.IDictionaryPropertyVisitor.md), [IListPropertyBagVisitor](Unity.Properties.IListPropertyBagVisitor.md), [IListPropertyVisitor](Unity.Properties.IListPropertyVisitor.md), [IPropertyBagVisitor](Unity.Properties.IPropertyBagVisitor.md), [IPropertyVisitor](Unity.Properties.IPropertyVisitor.md), [ISetPropertyVisitor](Unity.Properties.ISetPropertyVisitor.md)

## Declaration

```csharp

```

### Description

Base class for implementing algorithms using properties. This is an abstract class.  
  
 For more information on how to implement a property visitor by deriving from this class, including an example, refer to [Create a property visitor with the PropertyVisitor class](../Manual/property-visitors-PropertyVisitor.md)

### Public Methods

| Method | Description |
| --- | --- |
| [AddAdapter](Unity.Properties.PropertyVisitor.AddAdapter.md) | Adds an adapter to the visitor. |
| [RemoveAdapter](Unity.Properties.PropertyVisitor.RemoveAdapter.md) | Removes an adapter from the visitor. |

### Protected Methods

| Method | Description |
| --- | --- |
| [IsExcluded](Unity.Properties.PropertyVisitor.IsExcluded.md) | Called before visiting each property to determine if the property should be visited. |
| [VisitCollection](Unity.Properties.PropertyVisitor.VisitCollection.md) | Called when visiting any non-specialized collection property. |
| [VisitDictionary](Unity.Properties.PropertyVisitor.VisitDictionary.md) | Called when visiting a specialized dictionary property. |
| [VisitList](Unity.Properties.PropertyVisitor.VisitList.md) | Called when visiting a specialized list property. |
| [VisitProperty](Unity.Properties.PropertyVisitor.VisitProperty.md) | Called when visiting any leaf property with no specialized handling. |
| [VisitSet](Unity.Properties.PropertyVisitor.VisitSet.md) | Called when visiting a specialized set property. |
