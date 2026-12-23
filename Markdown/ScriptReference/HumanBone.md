---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HumanBone.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HumanBone.html"
source_sha256: a7bd39932c20152cd6d7ba97533bc8cc92b3a4aef013e432fd81ede550c8d313
---

# HumanBone

struct in
UnityEngine

/

Implemented in:[UnityEngine.AnimationModule](UnityEngine.AnimationModule.md)

## Declaration

```csharp

```

### Description

The mapping between a bone in the model and the conceptual bone in the Mecanim human anatomy.

The names of the Mecanim human bone and the bone in the model are stored along with the limiting muscle values that constrain the bone's rotation during animation.

```csharp
using UnityEngine;
using System.Collections.Generic;

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        Dictionary<string, string> boneName = new System.Collections.Generic.Dictionary<string, string>();
        boneName["Chest"] = "Bip001 Spine2";
        boneName["Head"] = "Bip001 Head";
        boneName["Hips"] = "Bip001 Pelvis";
        boneName["LeftFoot"] = "Bip001 L Foot";
        boneName["LeftHand"] = "Bip001 L Hand";
        boneName["LeftLowerArm"] = "Bip001 L Forearm";
        boneName["LeftLowerLeg"] = "Bip001 L Calf";
        boneName["LeftShoulder"] = "Bip001 L Clavicle";
        boneName["LeftUpperArm"] = "Bip001 L UpperArm";
        boneName["LeftUpperLeg"] = "Bip001 L Thigh";
        boneName["RightFoot"] = "Bip001 R Foot";
        boneName["RightHand"] = "Bip001 R Hand";
        boneName["RightLowerArm"] = "Bip001 R Forearm";
        boneName["RightLowerLeg"] = "Bip001 R Calf";
        boneName["RightShoulder"] = "Bip001 R Clavicle";
        boneName["RightUpperArm"] = "Bip001 R UpperArm";
        boneName["RightUpperLeg"] = "Bip001 R Thigh";
        boneName["Spine"] = "Bip001 Spine1";
        string[] humanName = HumanTrait.BoneName;
        HumanBone[] humanBones = new HumanBone[boneName.Count];
        int j = 0;
        int i = 0;
        while (i < humanName.Length)
        {
            if (boneName.ContainsKey(humanName[i]))
            {
                HumanBone humanBone = new HumanBone();
                humanBone.humanName = humanName[i];
                humanBone.boneName = boneName[humanName[i]];
                humanBone.limit.useDefaultValues = true;
                humanBones[j++] = humanBone;
            }
            i++;
        }
    }
}
```

Additional resources: [HumanDescription](HumanDescription.md), [AvatarBuilder](AvatarBuilder.md).

### Properties

| Property | Description |
| --- | --- |
| [boneName](HumanBone-boneName.md) | The name of the bone to which the Mecanim human bone is mapped. |
| [humanName](HumanBone-humanName.md) | The name of the Mecanim human bone to which the bone from the model is mapped. |
| [limit](HumanBone-limit.md) | The rotation limits that define the muscle for this bone. |
