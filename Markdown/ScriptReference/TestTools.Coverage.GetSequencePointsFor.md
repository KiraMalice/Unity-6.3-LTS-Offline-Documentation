---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TestTools.Coverage.GetSequencePointsFor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TestTools.Coverage.GetSequencePointsFor.html"
source_sha256: daa4d062765cdbaaaa7e57fd428e4bbd53be0ae5db238b7ec3dcd0ee2d388759
---

# [Coverage](TestTools.Coverage.md).GetSequencePointsFor

## Declaration

```csharp
public static CoveredSequencePoint[] GetSequencePointsFor(MethodBase method);
```

### Parameters

| Parameter | Description |
| --- | --- |
| method | The method to get the sequence points for. |

### Returns

**CoveredSequencePoint[]**
Array of sequence points.

### Description

Returns the coverage sequence points for the method you specify. See [CoveredSequencePoint](TestTools.CoveredSequencePoint.md) for more information about the coverage data this method returns.

```csharp
using UnityEngine;
using UnityEngine.TestTools;
using System.Reflection;

public class CoverageClass
{
    // A simple test method to get coverage information from.
    // If the method is called with incrementValue set to true,
    // the method will have complete coverage. If incrementValue
    // is false, the coverage will be incomplete.
    public int CoveredMethod(bool incrementValue)
    {
        int value = 0;
        if (incrementValue)
        {
            value++;
        }

        return value;
    }
}

public class CoverageExample : MonoBehaviour
{
    void Start()
    {
        // Create an instance of the test class and call the test method
        // to make sure the method has had some coverage. Note in this example,
        // we're passing false into the method to make sure the coverage
        // is incomplete.
        CoverageClass coverageClasss = new CoverageClass();
        int value = coverageClasss.CoveredMethod(false);

        // Use reflection to get the MethodBase for CoverageClass.CoveredMethod
        MethodBase coveredMethodBase = typeof(CoverageClass).GetMethod("CoveredMethod");
        // And get the sequence points for the method.
        CoveredSequencePoint[] sequencePoints = Coverage.GetSequencePointsFor(coveredMethodBase);

        for (int i = 0; i < sequencePoints.Length; i++)
        {
            Debug.Log("File: " + sequencePoints[i].filename);
            Debug.Log("Method Name: " + sequencePoints[i].method.ToString());
            Debug.Log("Line: " + sequencePoints[i].line + " Column: " + sequencePoints[i].column);
            Debug.Log(" IL Offset: " + sequencePoints[i].ilOffset + " Hit Count: " + sequencePoints[i].hitCount);
        }
    }
}
```
