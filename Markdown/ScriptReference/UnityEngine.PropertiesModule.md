---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UnityEngine.PropertiesModule.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UnityEngine.PropertiesModule.html"
source_sha256: bd35ed7b7a78ee240d477b930f8ee507215c9056b3d5da07ce2907f4d80506f9
---

# UnityEngine.PropertiesModule

## Declaration

```csharp

```

### Description

Interfaces and utilities to describe and visit data containers.

### Classes

| Class | Description |
| --- | --- |
| [ArrayPropertyBag<T0>](Unity.Properties.ArrayPropertyBag_1.md) | An IPropertyBag\_1 implementation for a built in array of TElement. |
| [ConcreteTypeVisitor](Unity.Properties.ConcreteTypeVisitor.md) | Base class to implement a visitor responsible for getting an object's concrete type as a generic. |
| [ContainerPropertyBag<T0>](Unity.Properties.ContainerPropertyBag_1.md) | Base class for implementing a static property bag for a specified container type. This is an abstract class. |
| [CreatePropertyAttribute](Unity.Properties.CreatePropertyAttribute.md) | Use this attribute to have a property generated for the member. |
| [DelegateProperty<T0,T1>](Unity.Properties.DelegateProperty_2.md) | Represents a value property. |
| [DictionaryPropertyBag<T0,T1>](Unity.Properties.DictionaryPropertyBag_2.md) | An IPropertyBag\_1 implementation for a Dictionary\_2 type. |
| [DontCreatePropertyAttribute](Unity.Properties.DontCreatePropertyAttribute.md) | Use this attribute to prevent have a property from being automatically generated on a public field. |
| [GeneratePropertyBagAttribute](Unity.Properties.GeneratePropertyBagAttribute.md) | Use this attribute to have the source generator generate property bags for a given type. |
| [GeneratePropertyBagsForAssemblyAttribute](Unity.Properties.GeneratePropertyBagsForAssemblyAttribute.md) | Use this attribute to enable the source generator to run on this assembly. |
| [GeneratePropertyBagsForTypeAttribute](Unity.Properties.GeneratePropertyBagsForTypeAttribute.md) | Use this attribute to have the source generator generate a property bag for a given type. This attribute works for the specified type ONLY, it does NOT include derived types. |
| [GeneratePropertyBagsForTypesQualifiedWithAttribute](Unity.Properties.GeneratePropertyBagsForTypesQualifiedWithAttribute.md) | Use this attribute to have the properties source generator generate property bags for types implementing the specified interface. |
| [HashSetPropertyBag<T0>](Unity.Properties.HashSetPropertyBag_1.md) | An IPropertyBag\_1 implementation for a HashSet\_1 type. |
| [IndexedCollectionPropertyBag<T0,T1>](Unity.Properties.IndexedCollectionPropertyBag_2.md) | An IPropertyBag\_1 implementation for a generic collection of elements which can be accessed by index. This is based on the IList\_1 interface. |
| [InvalidContainerTypeException](Unity.Properties.InvalidContainerTypeException.md) | The exception that is thrown when trying to visit an invalid container type. |
| [InvalidPathException](Unity.Properties.InvalidPathException.md) | The exception that is thrown when trying to resolve an invalid path. |
| [KeyValueCollectionPropertyBag<T0,T1,T2>](Unity.Properties.KeyValueCollectionPropertyBag_3.md) | An IPropertyBag\_1 implementation for a generic collection of key/value pairs using the IDictionary\_2 interface. |
| [KeyValuePairPropertyBag<T0,T1>](Unity.Properties.KeyValuePairPropertyBag_2.md) | A IPropertyBag\_1 implementation for a generic key/value pair. |
| [ListPropertyBag<T0>](Unity.Properties.ListPropertyBag_1.md) | A IPropertyBag\_1 implementation for a List\_1 type. |
| [MissingPropertyBagException](Unity.Properties.MissingPropertyBagException.md) | The exception that is thrown when trying to visit a container with no property bag. |
| [PathVisitor](Unity.Properties.PathVisitor.md) | Helper visitor to visit a single property using a specified PropertyPath. |
| [Property<T0,T1>](Unity.Properties.Property_2.md) | Base class for implementing properties. This is an abstract class. |
| [PropertyBag](Unity.Properties.PropertyBag.md) | The PropertyBag class provides access to registered property bag instances. |
| [PropertyBag<T0>](Unity.Properties.PropertyBag_1.md) | Base class for implementing a property bag for a specified container type. This is an abstract class. |
| [PropertyContainer](Unity.Properties.PropertyContainer.md) | The PropertyContainer class is used as the entry point to operate on data containers using properties. |
| [PropertyVisitor](Unity.Properties.PropertyVisitor.md) | Base class for implementing algorithms using properties. This is an abstract class. For more information on how to implement a property visitor by deriving from this class, including an example, refer to Create a property visitor with the PropertyVisitor class |
| [ReflectedMemberProperty<T0,T1>](Unity.Properties.ReflectedMemberProperty_2.md) | A ReflectedMemberProperty\_2 provides strongly typed access to an underlying FieldInfo or PropertyInfo object. |
| [SetPropertyBagBase<T0,T1>](Unity.Properties.SetPropertyBagBase_2.md) | A IPropertyBag\_1 implementation for a generic set of elements using the ISet\_1 interface. |
| [TypeConversion](Unity.Properties.TypeConversion.md) | Helper class to handle type conversion during properties API calls. |
| [TypeTraits](Unity.Properties.TypeTraits.md) | Helper class to avoid paying the cost of runtime type lookups. |
| [TypeTraits<T0>](Unity.Properties.TypeTraits_1.md) | Helper class to avoid paying the cost of runtime type lookups. This is also used to abstract underlying type info in the runtime (e.g. RuntimeTypeHandle vs StaticTypeReg) |
| [TypeUtility](Unity.Properties.TypeUtility.md) | Utility class around System.Type. |

### Structs

| Struct | Description |
| --- | --- |
| [AttributesScope](Unity.Properties.AttributesScope.md) | Scope for using a given set of attributes. |
| [ExcludeContext<T0,T1>](Unity.Properties.ExcludeContext_2.md) | Context object used during visitation to determine if a property should be visited or not. |
| [ExcludeContext<T0>](Unity.Properties.ExcludeContext_1.md) | Context object used during visitation to determine if a property should be visited or not. |
| [PropertyCollection<T0>](Unity.Properties.PropertyCollection_1.md) | The PropertyCollection\_1 struct provides enumerable access to all IProperty\_1 for a given PropertyBag\_1. |
| [PropertyPath](Unity.Properties.PropertyPath.md) | A PropertyPath is used to store a reference to a single property within a tree. |
| [PropertyPathPart](Unity.Properties.PropertyPathPart.md) | A PropertyPathPart represents a single element of the path. |
| [VisitContext<T0,T1>](Unity.Properties.VisitContext_2.md) | Context object used during visitation when a IProperty\_1 is visited. |
| [VisitContext<T0>](Unity.Properties.VisitContext_1.md) | Context object used during visitation when a IProperty\_1 is visited. |
| [VisitParameters](Unity.Properties.VisitParameters.md) | Custom parameters to use for visitation. |

### Enumerations

| Enumeration | Description |
| --- | --- |
| [InstantiationKind](Unity.Properties.InstantiationKind.md) | Describes how a new instance is created. |
| [PropertyPathPartKind](Unity.Properties.PropertyPathPartKind.md) | A PropertyPathPartKind specifies a type for a PropertyPathPart. |
| [TypeGenerationOptions](Unity.Properties.TypeGenerationOptions.md) | A set of options to customize the behaviour of the code generator. |
| [VisitExceptionKind](Unity.Properties.VisitExceptionKind.md) | Flags used to specify a set of exceptions. |
| [VisitReturnCode](Unity.Properties.VisitReturnCode.md) | Internal return code used during path visitation. |
