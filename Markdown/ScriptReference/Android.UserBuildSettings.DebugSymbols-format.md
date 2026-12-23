---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.UserBuildSettings.DebugSymbols-format.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.UserBuildSettings.DebugSymbols-format.html"
source_sha256: 06ab9cf3a6ade78b298c4ab8a2125fa456c8123c7bc4e4a1bbe776af126f9505
---

# [UserBuildSettings.DebugSymbols](Android.UserBuildSettings.DebugSymbols.md).format

## Declaration

```csharp
public static Unity.Android.Types.DebugSymbolFormat format;
```

### Description

Specifies the format for the symbols package.

You can package symbols as a zip file, directly embed those into the app bundle (aab), or use both methods.  
  
**Note:** Unity doesn’t embed symbols into an apk. In this case, upload a separate zip file with symbols.

```csharp
using UnityEditor.Android;
using Unity.Android.Types;

public class Settings
{
    public void Setup()
    {
        UserBuildSettings.DebugSymbols.format = DebugSymbolFormat.IncludeInBundle | DebugSymbolFormat.Zip | DebugSymbolFormat.LegacyExtensions;
    }
}
```
