---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GraphicsJobMode.Split.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GraphicsJobMode.Split.html"
source_sha256: 6eb66806fe3876709b47ea1f08d16521a740836269cb6380b293ecdc5e2700f5
---

# [GraphicsJobMode](GraphicsJobMode.md).Split

## Declaration

```csharp

```

### Description

Split Graphics Jobs.

The work is divided. The main thread writes Unity graphics commands and launches worker threads to handle them. The render thread, rather than directly processing these commands, starts its own set of worker threads to read and convert the Unity commands into native graphics commands.
