---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Application.GetStreamProgressForLevel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Application.GetStreamProgressForLevel.html"
source_sha256: f96505cb013553cab5ad1104808ab1ee41a532e25da2931654d708f3a6a424a3
---

**Method group is Obsolete**

# [Application](Application.md).GetStreamProgressForLevel

## Declaration

```csharp
Obsolete 


public static float GetStreamProgressForLevel(int levelIndex);
```

### Description

How far has the download progressed? [0...1].

In the webplayer this returns the progress of this level.  
  
Additional resources: [CanStreamedLevelBeLoaded](Application.CanStreamedLevelBeLoaded.md) function.  
  
 Webplayer support is not part of 5.4.0 and later.

---

## Declaration

```csharp
Obsolete 


public static float GetStreamProgressForLevel(string levelName);
```

### Description

How far has the download progressed? [0...1].

In the webplayer this returns the progress of this level.  
  
Additional resources: [CanStreamedLevelBeLoaded](Application.CanStreamedLevelBeLoaded.md) function.  
  
Webplayer support is not part of 5.4.0 and later.
