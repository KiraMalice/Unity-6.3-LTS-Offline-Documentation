---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.UserBuildSettings-linkTimeOptimization.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.UserBuildSettings-linkTimeOptimization.html"
source_sha256: 8cff3d5c7adf8f199bad5df2995adf43d670402f1933971eded01b6f991813f2
---

# [UserBuildSettings](Android.UserBuildSettings.md).linkTimeOptimization

## Declaration

```csharp
public static Unity.Android.Types.AndroidLinkTimeOptimization linkTimeOptimization;
```

### Description

Use the precompiled and link time optimized (ThinLTO) Unity engine code (libunity.so) for non-development builds.

Use this property for improved runtime performance and reduced memory usage. For more information, refer to the documentation on  [ThinLTO](https://clang.llvm.org/docs/ThinLTO.html).  
  
**Notes:**

- Only supported on Meta Quest. Unity ignores this property on unsupported platforms.
- You can use link time optimized Unity engine code if your project uses IL2CPP scripting backend and [Strip Engine Code](PlayerSettings-stripEngineCode.md) is disabled. This doesn't affect IL2CPP compilation.

```csharp
using UnityEditor.Android;
using Unity.Android.Types;

public class Settings
{
    public void Setup()
    {
        UserBuildSettings.linkTimeOptimization = AndroidLinkTimeOptimization.Thin;
    }
}
```
