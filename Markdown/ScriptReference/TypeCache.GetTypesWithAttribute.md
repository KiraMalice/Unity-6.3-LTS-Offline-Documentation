---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TypeCache.GetTypesWithAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TypeCache.GetTypesWithAttribute.html"
source_sha256: 4f4ae663825103b1b7bebd875eec37113a426d8aac2f6392d7c9bcbfd5206522
---

# [TypeCache](TypeCache.md).GetTypesWithAttribute

## Declaration

```csharp
public static TypeCache.TypeCollection GetTypesWithAttribute();
```

## Declaration

```csharp
public static TypeCache.TypeCollection GetTypesWithAttribute(Type attrType);
```

## Declaration

```csharp
public static TypeCache.TypeCollection GetTypesWithAttribute(string assemblyName);
```

## Declaration

```csharp
public static TypeCache.TypeCollection GetTypesWithAttribute(Type attrType,
string assemblyName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| attrType | Attribute type. |
| assemblyName | Optional assembly name. |

### Returns

**TypeCollection**
Returns an unordered collection of types. If assemblyName is specified, returns only types defined in this assembly.

### Description

Retrieves an unordered collection of types marked with the **T** attribute.

This method provides fast access to all classes loaded from a given assembly or all Unity domain assemblies and marked with a specific attribute. Types marked with ancestors of the specified attribute are also included in the result. The order of results is undefined.

```csharp
using UnityEditor;

public class Example
{
    static void ScanTypesWithAttribute()
    {
        var extractedTypes = TypeCache.GetTypesWithAttribute<CustomEditor>();
        foreach (var m in extractedTypes)
        {
            //...
        }
    }
}
```

**Note:** The returned [TypeCollection](TypeCache.TypeCollection.md) is read-only and thread-safe. The order of types in the collection is undefined.
