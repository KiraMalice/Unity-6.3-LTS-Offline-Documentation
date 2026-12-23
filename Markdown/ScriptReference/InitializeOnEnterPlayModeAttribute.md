---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/InitializeOnEnterPlayModeAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/InitializeOnEnterPlayModeAttribute.html"
source_sha256: 13cae30ce07c7c078767fcb80a85909f671697c1033afa4ac48ceae39cf6fd96
---

# InitializeOnEnterPlayModeAttribute

class in
UnityEditor

## Declaration

```csharp

```

### Description

Allow an editor class method to be initialized when Unity enters Play Mode.

Use to reset static fields in Editor classes on Enter Play Mode without Domain Reload.

```csharp
using UnityEngine;
using UnityEditor;

class MyAnotherClass
{
    static int s_MySimpleValue = 0;

    [InitializeOnEnterPlayMode]
    static void OnEnterPlaymodeInEditor(EnterPlayModeOptions options)
    {
        Debug.Log("Entering PlayMode");

        if (options.HasFlag(EnterPlayModeOptions.DisableDomainReload))
            s_MySimpleValue = 0;
    }
}
```

Or perform any other logic on Enter Play Mode.

```csharp
using UnityEngine;
using UnityEditor;

class MyClass
{
    static int s_MyValue = 0;

    static void MyClassPlaymodeSetup()
    {
        s_MyValue = 1000;
        //...
    }

    [InitializeOnEnterPlayMode]
    static void OnEnterPlaymodeInEditor(EnterPlayModeOptions options)
    {
        Debug.Log("Entering PlayMode");
        MyClassPlaymodeSetup();
    }
}
```
