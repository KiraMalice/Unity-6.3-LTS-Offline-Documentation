---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.PathVisitor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.PathVisitor.html"
source_sha256: e93d9827deed6ca6d834b66f3fba5bd7a01cac19b64eb7cf683db2b1abb000b7
---

# PathVisitor

class in
Unity.Properties

/

Implemented in:[UnityEngine.PropertiesModule](UnityEngine.PropertiesModule.md)

  

Implements interfaces:[IPropertyBagVisitor](Unity.Properties.IPropertyBagVisitor.md), [IPropertyVisitor](Unity.Properties.IPropertyVisitor.md)

## Declaration

```csharp

```

### Description

Helper visitor to visit a single property using a specified [PropertyPath](Unity.Properties.PropertyPath.md).

### Properties

| Property | Description |
| --- | --- |
| [Path](Unity.Properties.PathVisitor.Path.md) | The path to visit. |
| [ReadonlyVisit](Unity.Properties.PathVisitor.ReadonlyVisit.md) | Returns whether or not the visitor will write back values along the path. |
| [ReturnCode](Unity.Properties.PathVisitor.ReturnCode.md) | Returns the error code encountered while visiting the provided path. |

### Public Methods

| Method | Description |
| --- | --- |
| [Reset](Unity.Properties.PathVisitor.Reset.md) | Resets the state of the visitor. |

### Protected Methods

| Method | Description |
| --- | --- |
| [VisitPath](Unity.Properties.PathVisitor.VisitPath.md) | Method called when the visitor has successfully visited the provided path. |
