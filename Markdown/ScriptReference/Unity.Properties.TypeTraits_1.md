---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.TypeTraits_1.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.TypeTraits_1.html"
source_sha256: a068f953cfbdd1ecb73779b9d4b92ad226e3433b5e86346736533e3969f4470f
---

# TypeTraits<T0>

class in
Unity.Properties

/

Implemented in:[UnityEngine.PropertiesModule](UnityEngine.PropertiesModule.md)

## Declaration

```csharp

```

### Description

Helper class to avoid paying the cost of runtime type lookups.  
  
 This is also used to abstract underlying type info in the runtime (e.g. RuntimeTypeHandle vs StaticTypeReg)

### Static Properties

| Property | Description |
| --- | --- |
| [CanBeNull](Unity.Properties.TypeTraits_1.CanBeNull.md) | Gets a value indicating whether T can be null. i.e. The type is an object or nullable. |
| [IsAbstract](Unity.Properties.TypeTraits_1.IsAbstract.md) | Gets a value indicating whether T is an abstract type. |
| [IsAbstractOrInterface](Unity.Properties.TypeTraits_1.IsAbstractOrInterface.md) | Gets a value indicating whether T is an abstract or interface type. |
| [IsArray](Unity.Properties.TypeTraits_1.IsArray.md) | Gets a value indicating whether T is an array type. |
| [IsContainer](Unity.Properties.TypeTraits_1.IsContainer.md) | Gets a value indicating whether T is a property container type. |
| [IsEnum](Unity.Properties.TypeTraits_1.IsEnum.md) | Gets a value indicating whether T is an enum type. |
| [IsEnumFlags](Unity.Properties.TypeTraits_1.IsEnumFlags.md) | Gets a value indicating whether T is an flags enum type. |
| [IsInterface](Unity.Properties.TypeTraits_1.IsInterface.md) | Gets a value indicating whether T is an interface type. |
| [IsLazyLoadReference](Unity.Properties.TypeTraits_1.IsLazyLoadReference.md) | Gets a value indicating whether T is a UnityEngine.LazyLoadReference\_1 type. |
| [IsMultidimensionalArray](Unity.Properties.TypeTraits_1.IsMultidimensionalArray.md) | Gets a value indicating whether T is a multidimensional array type. |
| [IsNullable](Unity.Properties.TypeTraits_1.IsNullable.md) | Gets a value indicating whether T is a nullable type. |
| [IsObject](Unity.Properties.TypeTraits_1.IsObject.md) | Gets a value indicating whether T is Object type. |
| [IsPrimitive](Unity.Properties.TypeTraits_1.IsPrimitive.md) | Gets a value indicating whether T is a primitive type. |
| [IsPrimitiveOrString](Unity.Properties.TypeTraits_1.IsPrimitiveOrString.md) | Gets a value indicating whether T is a primitive or [[string ]] type. |
| [IsString](Unity.Properties.TypeTraits_1.IsString.md) | Gets a value indicating whether T is [[string ]] type. |
| [IsUnityObject](Unity.Properties.TypeTraits_1.IsUnityObject.md) | Gets a value indicating whether T is a UnityEngine.Object type. |
| [IsValueType](Unity.Properties.TypeTraits_1.IsValueType.md) | Gets a value indicating whether T is a value type. |
