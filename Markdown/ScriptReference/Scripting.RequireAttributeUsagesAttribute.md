---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Scripting.RequireAttributeUsagesAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Scripting.RequireAttributeUsagesAttribute.html"
source_sha256: d4c4a89582d933b366645a82362f8deb79aa134e1f56bb15e72b8cbfc05e4eaa
---

# RequireAttributeUsagesAttribute

class in
UnityEngine.Scripting

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Only allowed on attribute types. If the attribute type is marked, then so too will all CustomAttributes of that type.

Note that Low and Medium Managed Stripping Levels do not remove any CustomAttributes.

```csharp
using System;
using UnityEngine;
using UnityEngine.Scripting;

public class NewBehaviourScript : MonoBehaviour
{
    void Start()
    {
        var f = new Foo();
        foreach (var attr in f.GetType().CustomAttributes)
        {
            if (attr.AttributeType == typeof(TypeUsedAttribute))
            {
                Debug.Log(attr.AttributeType);
            }
        }
    }
}

[TypeUsed] // Will survive because TypeUsedAttribute is used
[Required] // Will survive because RequiredAttribute has the attribute [RequireAttributeUsages]
[UnusedAndNotRequiredAttribute] // Is considered valid for managed code stripping to remove
class Foo
{
}


class TypeUsedAttribute : Attribute
{
}

[RequireAttributeUsages]
class RequiredAttribute : Attribute
{
}

class UnusedAndNotRequiredAttribute : Attribute
{
}
```
