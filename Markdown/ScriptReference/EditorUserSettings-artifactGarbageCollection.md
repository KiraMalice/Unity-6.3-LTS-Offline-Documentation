---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorUserSettings-artifactGarbageCollection.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorUserSettings-artifactGarbageCollection.html"
source_sha256: e5e9ee9bb5e2ce2085be0c742fd6972bbfd0d5a96acd09041b0e78cbc82b2fb7
---

# [EditorUserSettings](EditorUserSettings.md).artifactGarbageCollection

## Declaration

```csharp
public static bool artifactGarbageCollection;
```

### Description

Control whether artifact garbage collection is performed when the Editor starts up.

By default, when you start the Editor, Unity removes unused artifact files in the Library folder, and removes their entries in the Asset Database. This is a form of garbage collection. This setting allows you to turn off the Asset Database garbage collection, so that previous artifact revisions which are no longer used are still preserved after restarting the Editor. This is useful if you need to debug unexpected import results.
