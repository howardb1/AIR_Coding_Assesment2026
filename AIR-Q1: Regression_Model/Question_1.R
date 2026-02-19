install.packages("readr")
install.packages("dplyr")

#Loading libraries for data import and manipulation
  #readr: for fast CSV reading 
  #dplyr: data cleaning and transformation

library(readr)
library(dplyr)

#Reads in the ccd_devices dataset
df <- read_csv("ccd_devices.csv")
View(df)


#handling the missing values
#Train of thought: I replaced 99 with NA so missing responses dont skew the summary stats or regression results
df <- df %>%
  mutate(
    SCH_INTERNET_WIFIENDEV = ifelse(SCH_INTERNET_WIFIENDEV == 99, NA, SCH_INTERNET_WIFIENDEV),  
    SCH_STATUS_CHARACTER = ifelse(SCH_STATUS_CHARTER == 99, NA, SCH_STATUS_CHARTER),             
    SCH_STATUS_MAGNET = ifelse(SCH_STATUS_MAGNET == 99, NA, SCH_STATUS_MAGNET)
  )

#Q1_A: Counting the schools with and without enough wifi enabled devices 
table(df$SCH_INTERNET_WIFIENDEV, useNA = "no")

  #Train of Thought: this lets me see how many schools report enough Wifi-enabled devices 
                    #compared to those that do not.

  #Results: 930- Don't
  #         4,029- Do





#Q1_B: Simple Regression, Chosen predictor- CHARTER SCHOOL STATUS

#This is handling the missing values for the variables for this model
model_data <- df %>%
  select(SCH_INTERNET_WIFIENDEV, SCH_STATUS_CHARTER) %>%
  na.omit()

#Fit a logistic regression model
#Logistic regression is best model algo to use due to outcome variable being binary
model_1 <- glm(
  SCH_INTERNET_WIFIENDEV ~ SCH_STATUS_CHARTER, 
  data = model_data, 
  family = binomial
)

summary(model_1)

#Train of thought: I chose charter school status as a predictor to examine whether 
                #school governance type is related to device availability  



#Q1_D: Improved Model- Magnet School Status

model_data2 <- df %>% 
  select(
    SCH_INTERNET_WIFIENDEV,
    SCH_STATUS_CHARTER,
    SCH_STATUS_MAGNET
  ) %>%
  na.omit()

#Fitting an expanded logistic regression model
model_2 <- glm(
  SCH_INTERNET_WIFIENDEV ~ SCH_STATUS_CHARTER + SCH_STATUS_MAGNET, 
  data = model_data2,
  family = binomial
)

summary(model_2)

# Train of thought: I added magnet school status to see whether including additional 
#school characteristics improves the models explanatory power



AIC(model_1, model_2)




