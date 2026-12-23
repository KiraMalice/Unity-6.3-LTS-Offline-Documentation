---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Actions.EditorAction.Finish.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Actions.EditorAction.Finish.html"
source_sha256: ab8ca395584e00e00b5e48f0568a4dbf41f460a503d9b33121f26e6267fe6370
---

# [EditorAction](Actions.EditorAction.md).Finish

## Declaration

```csharp
public void Finish(Actions.EditorActionResult result);
```

### Parameters

| Parameter | Description |
| --- | --- |
| result | The state that the [EditorAction](Actions.EditorAction.md) was finished in. |

### Description

Finishes an [EditorAction](Actions.EditorAction.md) with a specific result.

Call this method to forcibly end an active [EditorAction](Actions.EditorAction.md) with a [EditorActionResult](Actions.EditorActionResult.md). A common use is when implementing atomic actions that do not require interactivity.

```csharp
using UnityEngine;
using UnityEditor;
using UnityEditor.Actions;

public class SingleFrameActionSample : EditorAction
{
    [MenuItem("Test/Start Single Frame Action")]
    static void StartEditorActionSample()
    {
        Start(new SingleFrameActionSample(4));
    }

    int m_Value;

    public SingleFrameActionSample(int value)
    {
        m_Value = value;
        Finish(EditorActionResult.Success);
    }

    protected override void OnFinish(EditorActionResult result)
    {
        m_Value += 2;
        Debug.Log($"Action Finished [{result}] with value: {m_Value}");
    }
}
```
