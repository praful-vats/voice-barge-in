# Decision-theory references checked for the model

| Work | Problem and method | Relevance and limitation |
|---|---|---|
| Abraham Wald, 1945, “Sequential Tests of Statistical Hypotheses,” Annals of Mathematical Statistics. [DOI](https://doi.org/10.1214/aoms/1177731118) | Evidence accumulates through likelihood ratios, permitting sequential acceptance or rejection. | Baseline C uses fixed boundaries and a clipped score. Correlated cues, a bounded episode and an action delay place this implementation outside a blanket SPRT optimality claim. |
| Richard Bellman, 1952, “On the Theory of Dynamic Programming,” PNAS. [DOI](https://doi.org/10.1073/pnas.38.8.716) | Optimize a multi-stage decision by recursing on the remaining problem. | Motivates the stopping recurrence. The numeric cost model and quantization are project assumptions. |
| Richard D. Smallwood and Edward J. Sondik, 1973, “The Optimal Control of Partially Observable Markov Processes over a Finite Horizon,” Operations Research. [DOI](https://doi.org/10.1287/opre.21.5.1071) | Finite-horizon decision-making under partial observation uses belief-state information. | Our scalar posterior is sufficient only for the declared observation model. It does not encode a general correlated acoustic source or unknown transport state. |

Metadata for the two ACL conference entries uses W13-4063 and E09-1081 as the primary-record identifiers. The 2009 conference paper and its 2011 journal treatment have distinct records. A systematic survey would require further direct indexing and reference chaining.
