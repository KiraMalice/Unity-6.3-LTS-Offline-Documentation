---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/InitializeOnLoadMethodAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/InitializeOnLoadMethodAttribute.html"
source_sha256: f96d489b2e0cbe6d7d31d6dfb82d28bdc75f2140d9c97f9754d4f5c3578e0881
---

# InitializeOnLoadMethodAttribute

class in
UnityEditor

## Declaration

```csharp

```

### Description

Allow an editor class method to be initialized when Unity loads without action from the user.

```csharp
using UnityEngine;
using UnityEditor;

class MyClass
{
    [InitializeOnLoadMethod]
    static void OnProjectLoadedInEditor()
    {
        Debug.Log("Project loaded in Unity Editor");
    }
}
```
