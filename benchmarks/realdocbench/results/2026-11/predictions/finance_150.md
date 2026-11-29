# Fraud Indicator 6: Hotline Complaints

We have received more than 250,000 SBA OIG Hotline complaints and allegations of wrongdoing since the start of the pandemic. From that unprecedented number, our data analytics team has identified more than 90,000 actionable leads — representing more than 100 years of investigative case work.

We matched COVID-19 EIDL and PPP OIG Hotline complaints to loans, where possible, and categorized each complaint into one or more topics (see Figure 7). Specifically, we used text mining to extract data, such as loan numbers, application numbers, and tax ID numbers from the complaint narratives. We then used topic modeling to group the complaints into types based on the complaint narrative. Some topics, such as a business misusing funds or identity theft, had a higher probability of being fraudulent and are included in this report.

<figure type="FLOWCHART">
Figure 7: OIG Hotline complaint categorization

```diagram/mermaid
flowchart LR
n1["Hotline<br>Complaint<br>Narrative Text"]
subgraph g1["Text Only"]
n2["Remove Non-Words"] --> n3["Remove Irrelevant Words"] --> n4["Standardize Important Words"] --> n5["Determine Complaint Topic with Topic Model"]
end
subgraph g2["Numbers Only"]
n6["Text Mine Tax ID and DUNS Numbers"] --> n7["Text Mine Loan and Application Numbers"] --> n8["Link Complaints to Loan Data"] --> n9["Determine SBA Nexus from Loan Funding"]
end
n10["Flag Loans with Disbursed Funds and a Complaint About Fraud"]
n1 --> n2
n1 --> n6
n5 --> n10
n9 --> n10
```

Source: OIG generated from data analytics information

<description>Process flowchart with two parallel pipelines, Text Only and Numbers Only, both fed by the Hotline Complaint Narrative Text and both ending at a red flags icon. Each step is a chevron arrow.</description>
</figure>

## Case Example: Kickback Scheme

Several of our cases demonstrate how OIG Hotline complaints play an integral part in complex investigations (see Figure 8). For example, one case totaling $500,000 of COVID-19 EIDL and PPP fraud involving three suspects led us to trace the movement of funds among several co-conspirators. This ultimately revealed a sprawling conspiracy involving over 1,300 non-existent businesses and up to $140 million in potential fraud. Our data analytics team indicates this one case could further reveal about $625 million in potential fraud.

18

<!-- doc_id=parse-xxxxxxxxxxxxxxxxxxxxxxxxxx -->