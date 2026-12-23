---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorUserBuildSettings-androidCreateSymbolsZip.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorUserBuildSettings-androidCreateSymbolsZip.html"
source_sha256: 30131f47645eef6cada6532f865d4a99c22ce52e014b057e1ef153c84f532ff5
---

**Method group is Obsolete**

# [EditorUserBuildSettings](EditorUserBuildSettings.md).androidCreateSymbolsZip

## Declaration

```csharp
Obsolete 

public static bool androidCreateSymbolsZip;
```

### Description

Set to true to create a symbols.zip file in the same location as the .apk or .aab file.

The file name contains bundle version and bundle version code. Library symbols are packed inside. They can be used to symbolicate stack traces.  
  
**Note:** `androidCreateSymbolsZip` is obsolete. Use [UserBuildSettings.DebugSymbols.level](Android.UserBuildSettings.DebugSymbols-level.md) instead.
