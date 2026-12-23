---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VersionControl.Provider.UpdateSettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VersionControl.Provider.UpdateSettings.html"
source_sha256: ba335691981e7b03fa3a5617687a37253b3f122d29c5e0e1804289f863128d7b
---

# [Provider](VersionControl.Provider.md).UpdateSettings

## Declaration

```csharp
public static VersionControl.Task UpdateSettings();
```

### Description

Starts a task that sends the version control settings to the version control system.

The settings can be found in the Project Settings, Version Control tab and include version control password, username, server, workspace etc. The task can be used to reconnect to an existing version control system after making changes to the version control credentials.
