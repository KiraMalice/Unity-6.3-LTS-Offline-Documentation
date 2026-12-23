---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.IUnityLinkerProcessor.GenerateAdditionalLinkXmlFile.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.IUnityLinkerProcessor.GenerateAdditionalLinkXmlFile.html"
source_sha256: 2a8ebe198c31f45c678327f0d68fb6d298e122449e38036ebd745cdc022edd83
---

# [IUnityLinkerProcessor](Build.IUnityLinkerProcessor.md).GenerateAdditionalLinkXmlFile

## Declaration

```csharp
public string GenerateAdditionalLinkXmlFile(Build.Reporting.BuildReport report,
UnityLinker.UnityLinkerBuildPipelineData data);
```

### Parameters

| Parameter | Description |
| --- | --- |
| report | The current built report. |
| data | Information about the current run of UnityLinker. |

### Returns

**string**
The file path to the generated link.xml file. If the path is relative, GenerateAdditionalLinkXmlFile combines it with the working directory to make an absolute path.

### Description

Generates additional link.xml files for preserving additional types and their members.
