---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Social.ReportProgress.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Social.ReportProgress.html"
source_sha256: 00c0db01868262d29c54d3c35172271136467766f207bec92a1e05789978e18f
---

**Method group is Obsolete**

# [Social](Social.md).ReportProgress

## Declaration

```csharp
Obsolete 


public static void ReportProgress(string achievementID,
double progress,
Action<bool> callback);
```

### Description

Reports the progress of an achievement.

The achievement ID number must match an achievement description associated with this application. Reporting a progress of 0.0 usually means the achievement can be shown if it was hidden before. Depending on the platform, partial progress cannot always be reported, in which case 100.0 is the only other value which can be used.
