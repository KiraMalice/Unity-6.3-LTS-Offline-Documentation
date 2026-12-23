---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.ConcreteTypeVisitor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.ConcreteTypeVisitor.html"
source_sha256: 2460954ac61183b3887bfe31bae611cd0f47d7bc5320f9e94f6502f33397f249
---

# ConcreteTypeVisitor

class in
Unity.Properties

/

Implemented in:[UnityEngine.PropertiesModule](UnityEngine.PropertiesModule.md)

  

Implements interfaces:[IPropertyBagVisitor](Unity.Properties.IPropertyBagVisitor.md)

## Declaration

```csharp

```

### Description

Base class to implement a visitor responsible for getting an object's concrete type as a generic.

It is required that the visited object is a container type with a property bag.

### Protected Methods

| Method | Description |
| --- | --- |
| [VisitContainer](Unity.Properties.ConcreteTypeVisitor.VisitContainer.md) | Implement this method to receive the strongly typed callback for a given container. |
