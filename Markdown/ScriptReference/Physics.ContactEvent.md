---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Physics.ContactEvent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Physics.ContactEvent.html"
source_sha256: 2633e7a337de823f5113ca5fdc69e6bec6054327d17880b60f0607cacfa007ee
---

# [Physics](Physics.md).ContactEvent

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| value | A delegate to call. |

### Description

Subscribe to this event to read all collisions that occurred during the physics simulation step.

Each subscriber to this event gets invoked with a physics scene and a native array of [ContactPairHeader](ContactPairHeader.md)s. Each [ContactPairHeader](ContactPairHeader.md) contains an array of [ContactPair](ContactPair.md)s and each [ContactPair](ContactPair.md) contains an array of [ContactPairPoint](ContactPairPoint.md)s.  
  
You can use this event to speed up contact processing as it's a lot faster than [MonoBehaviour.OnCollisionEnter](MonoBehaviour.OnCollisionEnter.md) and other messages. You can also use this event to schedule jobs that use the provided native array. Jobs that are scheduled from this event must be completed before the next [Physics.Simulate](Physics.Simulate.md), [PhysicsScene.Simulate](PhysicsScene.Simulate.md), or [PhysicsScene.RunSimulationStages](PhysicsScene.RunSimulationStages.md) with the [SimulationStage.RunSimulation](SimulationStage.RunSimulation.md) stage call. By default a good place to complete these jobs is [MonoBehaviour.FixedUpdate](MonoBehaviour.FixedUpdate.md).  
  
Notes:

- Only Collider collisions are reported in this event and no trigger events will appear in the provided buffer.
- All the data in the provided buffer is read-only. No writes are permited.
- The event is invoked after the transform sync.
- To receive contacts from a Collider, set the [Collider.providesContacts](Collider-providesContacts.md) property to `true` or attach a [MonoBehaviour](MonoBehaviour.md) script with an OnCollisionStay method.

```csharp
using System.Collections.Generic;
using Unity.Collections;
using Unity.Jobs;
using UnityEngine;

public class BounceScipt : MonoBehaviour
{
    [SerializeField]
    private float m_ImpulseMultiplier = 5f;

    private struct JobResultStruct
    {
        public EntityId thisEntityId;
        public EntityId otherEntityId;
        public Vector3 averageNormal;
    }

    private NativeArray<JobResultStruct> m_ResultsArray;
    private int m_Count;
    private JobHandle m_JobHandle;

    private readonly Dictionary<EntityId, Rigidbody> m_RigidbodyMapping = new Dictionary<EntityId, Rigidbody>();

    private void OnEnable()
    {
        m_ResultsArray = new NativeArray<JobResultStruct>(16, Allocator.Persistent);

        Physics.ContactEvent += Physics_ContactEvent;

        var allRBs = FindObjectsByType<Rigidbody>(FindObjectsSortMode.None);
        foreach (var rb in allRBs)
            m_RigidbodyMapping.Add(rb.GetEntityId(), rb);
    }

    private void OnDisable()
    {
        m_JobHandle.Complete();
        m_ResultsArray.Dispose();

        Physics.ContactEvent -= Physics_ContactEvent;

        m_RigidbodyMapping.Clear();
    }

    private void FixedUpdate()
    {
        m_JobHandle.Complete(); // The buffer is valid until the next Physics.Simulate() call. Be it internal or manual

        // Do something with the contact data.
        // E.g. Add force based on the average contact normal for that body
        for (int i = 0; i < m_Count; i++)
        {
            var result = m_ResultsArray[i];

            // TryGetValue skips bodies that the mapping doesn't contain, either because they were
            // created after OnEnable or because that side of the pair has no body (EntityId.None).
            // The bool check then skips any body that has been destroyed since OnEnable.
            if (m_RigidbodyMapping.TryGetValue(result.thisEntityId, out var rb0) && rb0)
                rb0.AddForce(result.averageNormal * m_ImpulseMultiplier, ForceMode.Impulse);

            if (m_RigidbodyMapping.TryGetValue(result.otherEntityId, out var rb1) && rb1)
                rb1.AddForce(result.averageNormal * -m_ImpulseMultiplier, ForceMode.Impulse);
        }
    }

    private void Physics_ContactEvent(PhysicsScene scene, NativeArray<ContactPairHeader>.ReadOnly pairHeaders)
    {
        int n = pairHeaders.Length;

        if (m_ResultsArray.Length < n)
        {
            m_ResultsArray.Dispose();
            m_ResultsArray = new NativeArray<JobResultStruct>(Mathf.NextPowerOfTwo(n), Allocator.Persistent);
        }

        m_Count = n;

        AddForceJob job = new AddForceJob()
        {
            pairHeaders = pairHeaders,
            resultsArray = m_ResultsArray
        };

        m_JobHandle = job.Schedule(n, 256);
    }

    private struct AddForceJob : IJobParallelFor
    {
        [ReadOnly]
        public NativeArray<ContactPairHeader>.ReadOnly pairHeaders;

        public NativeArray<JobResultStruct> resultsArray;

        public void Execute(int index)
        {
            Vector3 averageNormal = Vector3.zero;
            int count = 0;

            for (int j = 0; j < pairHeaders[index].pairCount; j++)
            {
                ref readonly var pair = ref pairHeaders[index].GetContactPair(j);

                if (pair.IsCollisionExit)
                    continue;

                for (int k = 0; k < pair.ContactCount; k++)
                {
                    ref readonly var contact = ref pair.GetContactPoint(k);
                    averageNormal += contact.Normal;
                }

                count += pair.ContactCount;
            }

            if (count != 0)
                averageNormal /= (float)count;

            JobResultStruct result = new JobResultStruct()
            {
                thisEntityId = pairHeaders[index].bodyEntityId,
                otherEntityId = pairHeaders[index].otherBodyEntityId,
                averageNormal = averageNormal
            };

            resultsArray[index] = result;
        }
    }
}
```

This script reads all the contacts in the buffer and computes the average normal for each ContactPairHeader. Then applies a force based on the result.
