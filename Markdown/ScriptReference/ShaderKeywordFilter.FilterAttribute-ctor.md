---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderKeywordFilter.FilterAttribute-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderKeywordFilter.FilterAttribute-ctor.html"
source_sha256: 82f78dca7b8e81fdf5957227b837e875b3db944407bcc4653d76f1c922ef14e4
---

# FilterAttribute Constructor

## Declaration

```csharp
public FilterAttribute(ShaderKeywordFilter.FilterAction action,
ShaderKeywordFilter.FilterAttribute.Precedence precedence,
ShaderKeywordFilter.FilterAttribute.EvaluationMode evaluationMode,
object condition,
string fileName,
int lineNumber,
params string[] keywordNames);
```

### Parameters

| Parameter | Description |
| --- | --- |
| action | The filter action this attribute triggers. |
| precedence | The mode of precedence between this attribute and any attributes evaluated before this. |
| evaluationMode | The condition evaluation mode that's used to decide whether the condition is expected to match or not. |
| condition | The value that's being compared against the targeted data field. The comparison outcome determines the filter behavior. |
| fileName | The path of the file this attribute is in. Automatically filled by default. |
| lineNumber | The line number of this attribute. Automatically filled by default. |
| keywordNames | An array of shader keyword names this filter attribute affects. |

### Description

Tell the shader system which shader keywords to include in or exclude from the build, based on the data field underneath.
