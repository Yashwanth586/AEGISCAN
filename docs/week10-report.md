\# AEGISCAN – Week 10 Report

\## Feature Engineering and Machine Learning-Based CAN Intrusion Detection



\### 1. Introduction

Week 10 focuses on improving CAN cybersecurity through feature engineering and machine learning. An Isolation Forest algorithm is implemented to identify anomalous CAN traffic and compare its performance with the rule-based detection system developed in Week 9.



\### 2. Dataset Information

The security dataset contains 272 CAN records.



\- Total records: 272

\- Normal records: 252

\- Anomalous records: 20

\- Normal traffic: 92.65%

\- Anomalous traffic: 7.35%



\### 3. Feature Engineering

Feature engineering converts raw CAN messages into numerical features suitable for machine learning.



The following 10 features were generated:



1\. can\_id\_numeric

2\. frequency\_hz

3\. payload\_length

4\. byte\_mean

5\. byte\_std

6\. byte\_min

7\. byte\_max

8\. zero\_bytes

9\. nonzero\_bytes

10\. inter\_arrival\_s



The engineered dataset was saved as:



`data/week10\_engineered\_features.csv`



\### 4. Statistical Analysis and Visualization

The following visualizations were generated:



\- Normal vs Anomalous CAN Traffic Distribution

\- CAN Message Frequency Comparison

\- CAN Message Inter-arrival Time

\- CAN Attack Distribution



These graphs help identify differences between normal and suspicious CAN traffic patterns.



\### 5. Machine Learning Implementation

The Isolation Forest algorithm was implemented using Scikit-learn.



Isolation Forest is an unsupervised machine learning algorithm that identifies unusual observations by isolating them from the majority of the dataset.



Dataset split:

\- Training records: 189

\- Testing records: 83



\### 6. Machine Learning Performance



| Metric | Result |

|---|---:|

| Accuracy | 96.39% |

| Precision | 86.96% |

| Recall | 100% |

| F1 Score | 93.02% |



\### 7. Confusion Matrix



| Actual / Predicted | Normal | Anomalous |

|---|---:|---:|

| Normal | 60 | 3 |

| Anomalous | 0 | 20 |



The model correctly classified all 20 anomalous records. However, 3 normal records were incorrectly identified as anomalous.



\### 8. Rule-Based vs Machine Learning Comparison



| Metric | Week 9 Rule-Based | Week 10 Isolation Forest |

|---|---:|---:|

| Accuracy | 100% | 96.39% |

| Precision | 100% | 86.96% |

| Recall | 100% | 100% |

| F1 Score | 100% | 93.02% |



The comparison indicates that the rule-based system performed better on the evaluated dataset. The machine learning model provides an additional approach for identifying unusual traffic patterns.



\### 9. Generated Output Files



\- week10\_engineered\_features.csv

\- week10\_statistical\_summary.csv

\- week10\_traffic\_distribution.png

\- week10\_frequency\_comparison.png

\- week10\_interarrival\_comparison.png

\- week10\_attack\_distribution.png

\- week10\_ml\_confusion\_matrix.png

\- week10\_ml\_results.csv

\- week10\_detection\_comparison.csv

\- week10\_detection\_comparison.png

\- week10\_detection\_comparison\_details.csv



\### 10. Conclusion

Week 10 successfully implemented feature engineering and machine learning-based anomaly detection for the AEGISCAN project.



The Isolation Forest model achieved 96.39% accuracy and 100% recall on the evaluated test set.



The comparison between rule-based detection and machine learning provides a foundation for developing a more comprehensive CAN intrusion detection system for electric vehicles.



\### 11. Future Scope

\- Improve machine learning performance.

\- Evaluate the model using additional CAN datasets.

\- Investigate false positive detections.

\- Integrate machine learning with the existing rule-based detection system.

\- Develop a unified real-time CAN intrusion detection architecture.

