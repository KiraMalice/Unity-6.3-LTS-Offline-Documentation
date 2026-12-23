---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderKeywordFilter.RemoveOrSelectAttribute-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderKeywordFilter.RemoveOrSelectAttribute-ctor.html"
source_sha256: 07e72e63e88c305fbcd9fd7d8eb4003f6c65b7e4150d18381532674176cf189c
---

# RemoveOrSelectAttribute Constructor

## Declaration

```csharp
public RemoveOrSelectAttribute(object condition,
bool overridePriority,
string filePath,
int lineNumber,
params string[] keywordNames);
```

### Parameters

| Parameter | Description |
| --- | --- |
| condition | Unity compares the data field to this value. The outcome determines the filter behavior. |
| overridePriority | Whether this filter attribute overrides filter attributes that are already active on the same keywords. The default is `false`. |
| filePath | The path of the file this attribute is in. Automatically filled by default. |
| lineNumber | The line number of this attribute. Automatically filled by default. |
| keywordNames | An array of shader keyword names the filter attribute will apply to. |

### Description

Either remove or include the specified shader keywords in the build, depending on the data field underneath.

Additional resources: [FilterAttribute](ShaderKeywordFilter.FilterAttribute.md).
