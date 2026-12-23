---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TypeCache.GetMethodsWithAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TypeCache.GetMethodsWithAttribute.html"
source_sha256: f3e144024740d5b0dc6ddb5e35b26ef7c8db33d7f85311cefdc36822a0d48fe5
---

# [TypeCache](TypeCache.md).GetMethodsWithAttribute

## Declaration

```csharp
public static TypeCache.MethodCollection GetMethodsWithAttribute();
```

## Declaration

```csharp
public static TypeCache.MethodCollection GetMethodsWithAttribute(Type attrType);
```

## Declaration

```csharp
public static TypeCache.MethodCollection GetMethodsWithAttribute(string assemblyName);
```

## Declaration

```csharp
public static TypeCache.MethodCollection GetMethodsWithAttribute(Type attrType,
string assemblyName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| attrType | Attribute type. |
| assemblyName | Optional assembly name. |

### Returns

**MethodCollection**
Returns an unordered [MethodInfo](Profiling.FrameDataView.MethodInfo.md) collection of methods marked with the **T** attribute. If assemblyName is specified, returns only methods defined in this assembly.

### Description

Retrieves an unordered collection of methods marked with the **T** attribute.

This method provides fast access to all methods loaded from a given assembly or all Unity domain assemblies and marked with a specific attribute. Methods marked with ancestors of the specified attribute are also included in the result. The order of results is undefined.

```csharp
using UnityEditor;
using System.Collections.Generic;

public class Example
{
    static void ScanInitializeOnLoadMethods()
    {
        var extractedMethods = TypeCache.GetMethodsWithAttribute<InitializeOnLoadMethodAttribute>();
        foreach (var m in extractedMethods)
        {
            if (m.IsPrivate)
                continue;
            //...
        }

        for (int i = 0; i < extractedMethods.Count; ++i)
        {
            if (extractedMethods[i].IsPublic)
                continue;
            //...
        }
    }
}
```

**Note:** The returned [MethodCollection](TypeCache.MethodCollection.md) is read-only and thread-safe. The order of [MethodInfo](Profiling.FrameDataView.MethodInfo.md) in the collection is undefined.
