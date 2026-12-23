---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ObjectNames.NicifyVariableName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ObjectNames.NicifyVariableName.html"
source_sha256: 4f0eba77399521d2a97addeedb6764a89224defef0ce1ab59570761c28a1219c
---

# [ObjectNames](ObjectNames.md).NicifyVariableName

## Declaration

```csharp
public static string NicifyVariableName(string name);
```

### Description

Make a displayable name for a variable.

This function will insert spaces before capital letters and remove optional `m_`, `_`
or `k` followed by uppercase letter in front of the name.

```csharp
using UnityEngine;
using UnityEditor;

public class Example : MonoBehaviour
{
    private void Start()
    {
        // prints "My Variable"
        print(ObjectNames.NicifyVariableName("MyVariable"));
        // prints "The Other Variable"
        print(ObjectNames.NicifyVariableName("m_TheOtherVariable"));
        // prints "Some Constant"
        print(ObjectNames.NicifyVariableName("kSomeConstant"));
    }
}
```
