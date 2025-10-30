class univariate():
    
    def quanQual(dataset):
        quan=[]
        qual=[]
        for columnName in dataset.columns:
            if(dataset[columnName].dtype=='O'):
                qual.append(columnName)
            else:
                quan.append(columnName) 
        return quan,qual
        

    def freqTable(columnName,dataset):
        freqTable=pd.DataFrame(columns=["Unique_values","Frequency","Relative_Frequency","Cumsum"])
        freqTable["Unique_values"]=dataset[columnName].value_counts().index
        freqTable["Frequency"]=dataset[columnName].value_counts().values
        freqTable["Relative_Frequency"]=(freqTable["Frequency"]/103)
        freqTable["Cumsum"]=freqTable["Relative_Frequency"].cumsum()
        return freqTable  
        

    def univariate(dataset,quan):
        descriptive=pd.DataFrame(index= ["Mean","Median","Mode","Q1:25%","Q2:50%",
                                         "Q3:75%","99%","Q4:100%","IQR","1.5rule","Greater","Lesser","Min","Max"],columns=quan)
        for columnName in quan:
            descriptive.loc["Mean", columnName] = dataset[columnName].mean()
            descriptive.loc["Median", columnName] = dataset[columnName].median()
            descriptive.loc["Mode", columnName] = dataset[columnName].mode()[0]
            descriptive.loc["Q1:25%", columnName]=dataset.describe()[columnName]["25%"]
            descriptive.loc["Q2:50%", columnName]=dataset.describe()[columnName]["50%"]
            descriptive.loc["Q3:75%", columnName]=dataset.describe()[columnName]["75%"]
            descriptive.loc["99%", columnName]=np.percentile(dataset[columnName],99)
            descriptive.loc["Q4:100%", columnName]=dataset.describe()[columnName]["max"]
            descriptive.loc["IQR", columnName]=descriptive.loc["Q3:75%", columnName]-descriptive.loc["Q1:25%", columnName]
            descriptive.loc["1.5rule", columnName]=1.5*descriptive.loc["IQR", columnName]
            descriptive.loc["Greater", columnName]=descriptive.loc["Q3:75%", columnName]+descriptive.loc["1.5rule", columnName]
            descriptive.loc["Lesser", columnName]=descriptive.loc["Q1:25%", columnName]-descriptive.loc["1.5rule", columnName]
            descriptive.loc["Min", columnName]=dataset[columnName].min()
            descriptive.loc["Max", columnName]=dataset[columnName].max()
        return descriptive

    
    def outlierColumnnames(quan,descriptive):
        lesser=[]
        greater=[]
        for columnName in quan:
            if(descriptive.loc["Min", columnName]<descriptive.loc["Lesser", columnName]):
                lesser.append(columnName)
            if(descriptive.loc["Max", columnName]>descriptive.loc["Greater", columnName]):
                greater.append(columnName)
        return lesser,greater


    def replaceOutliers(quan,dataset):
        lesser=[]
        greater=[]
        for columnName in lesser:
            dataset.loc[dataset[columnName] < descriptive.loc["Lesser", columnName], columnName] = descriptive.loc["Lesser", columnName]
            for columnName in greater:
                dataset.loc[dataset[columnName] > descriptive.loc["Greater", columnName], columnName] = descriptive.loc["Greater", columnName]
                for columnName in quan:
                    if(descriptive.loc["Min", columnName]<descriptive.loc["Lesser", columnName]):
                        lesser.append(columnName)
                    if(descriptive.loc["Max", columnName]>descriptive.loc["Greater", columnName]):
                        greater.append(columnName)
        return lesser,greater
                