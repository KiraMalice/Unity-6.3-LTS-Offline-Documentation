---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TypeCache.GetFieldsWithAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TypeCache.GetFieldsWithAttribute.html"
source_sha256: d27253c1333f4e5f0cf84caf5d668e0f4f5b50c768223a5f360bd48ee6fdaeaf
---

# [TypeCache](TypeCache.md).GetFieldsWithAttribute

## Declaration

```csharp
public static TypeCache.FieldInfoCollection GetFieldsWithAttribute();
```

## Declaration

```csharp
public static TypeCache.FieldInfoCollection GetFieldsWithAttribute(Type attrType);
```

## Declaration

```csharp
public static TypeCache.FieldInfoCollection GetFieldsWithAttribute(string assemblyName);
```

## Declaration

```csharp
public static TypeCache.FieldInfoCollection GetFieldsWithAttribute(Type attrType,
string assemblyName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| attrType | Attribute type. |
| assemblyName | Optional assembly name. |

### Returns

**FieldInfoCollection**
Returns an unordered FieldInfo collection of fields marked with the **T** attribute. If assemblyName is specified, returns only fields defined in this assembly.

### Description

Retrieves an unordered collection of fields marked with the **T** attribute.

This method provides fast access to all class fields loaded from a given assembly or all Unity domain assemblies and marked with a specific attribute. Fields marked with ancestors of the specified attribute are also included in the result. The order of results is undefined.

```csharp
using UnityEditor;
using System;
using System.Collections.Generic;

public class Example
{
    class MyAttribute : Attribute {}

    [MyAttribute]
    static int s_MyField;

    static void ScanStaticFieldsMarkedWithMyAttribute()
    {
        var extractedFields = TypeCache.GetFieldsWithAttribute<MyAttribute>();
        foreach (var fi in extractedFields)
        {
            if (!fi.IsStatic)
                continue;
            //...
        }
    }
}
```

**Note:** The returned [FieldInfoCollection](TypeCache.FieldInfoCollection.md) is read-only and thread-safe. The order of FieldInfo in the collection is undefined.
