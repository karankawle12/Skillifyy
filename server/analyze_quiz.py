{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 1,
   "id": "8289ae09",
   "metadata": {
    "_cell_guid": "b1076dfc-b9ad-4769-8c92-a6c4dae69d19",
    "_uuid": "8f2839f25d086af736a60e9eeb907d3b93b6e0e5",
    "execution": {
     "iopub.execute_input": "2026-04-24T22:31:28.025435Z",
     "iopub.status.busy": "2026-04-24T22:31:28.025095Z",
     "iopub.status.idle": "2026-04-24T22:31:29.175612Z",
     "shell.execute_reply": "2026-04-24T22:31:29.174633Z"
    },
    "papermill": {
     "duration": 1.160894,
     "end_time": "2026-04-24T22:31:29.177664+00:00",
     "exception": false,
     "start_time": "2026-04-24T22:31:28.016770+00:00",
     "status": "completed"
    },
    "tags": []
   },
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "/kaggle/input/datasets/anhtu96/ednet-kt34/KT4_merged.feather\n",
      "/kaggle/input/datasets/anhtu96/ednet-kt34/KT3_merged.feather\n",
      "/kaggle/input/datasets/tandooriwick/black-mamba/KT4_merged.feather\n",
      "/kaggle/input/datasets/tandooriwick/black-mamba/KT3_merged.feather\n",
      "/kaggle/input/datasets/tandooriwick/black-mamba/2012-2013-data-with-predictions-4-final.csv\n",
      "/kaggle/input/datasets/tandooriwick/skillify/2012-2013-data-with-predictions-4-final.csv\n",
      "/kaggle/input/models/google/gemma-4/transformers/gemma-4-26b-a4b/1/model.safetensors.index.json\n",
      "/kaggle/input/models/google/gemma-4/transformers/gemma-4-26b-a4b/1/config.json\n",
      "/kaggle/input/models/google/gemma-4/transformers/gemma-4-26b-a4b/1/model-00001-of-00002.safetensors\n",
      "/kaggle/input/models/google/gemma-4/transformers/gemma-4-26b-a4b/1/model-00002-of-00002.safetensors\n",
      "/kaggle/input/models/google/gemma-4/transformers/gemma-4-26b-a4b/1/README.md\n",
      "/kaggle/input/models/google/gemma-4/transformers/gemma-4-26b-a4b/1/tokenizer.json\n",
      "/kaggle/input/models/google/gemma-4/transformers/gemma-4-26b-a4b/1/tokenizer_config.json\n",
      "/kaggle/input/models/google/gemma-4/transformers/gemma-4-26b-a4b/1/processor_config.json\n",
      "/kaggle/input/models/google/gemma-4/transformers/gemma-4-26b-a4b/1/generation_config.json\n"
     ]
    }
   ],
   "source": [
    "# This Python 3 environment comes with many helpful analytics libraries installed\n",
    "# It is defined by the kaggle/python Docker image: https://github.com/kaggle/docker-python\n",
    "# For example, here's several helpful packages to load\n",
    "\n",
    "import numpy as np # linear algebra\n",
    "import pandas as pd # data processing, CSV file I/O (e.g. pd.read_csv)\n",
    "\n",
    "# Input data files are available in the read-only \"../input/\" directory\n",
    "# For example, running this (by clicking run or pressing Shift+Enter) will list all files under the input directory\n",
    "\n",
    "import os\n",
    "for dirname, _, filenames in os.walk('/kaggle/input'):\n",
    "    for filename in filenames:\n",
    "        print(os.path.join(dirname, filename))\n",
    "\n",
    "# You can write up to 20GB to the current directory (/kaggle/working/) that gets preserved as output when you create a version using \"Save & Run All\" \n",
    "# You can also write temporary files to /kaggle/temp/, but they won't be saved outside of the current session"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 2,
   "id": "64be9caa",
   "metadata": {
    "execution": {
     "iopub.execute_input": "2026-04-24T22:31:29.192584Z",
     "iopub.status.busy": "2026-04-24T22:31:29.191560Z",
     "iopub.status.idle": "2026-04-24T22:31:29.196381Z",
     "shell.execute_reply": "2026-04-24T22:31:29.195442Z"
    },
    "papermill": {
     "duration": 0.014213,
     "end_time": "2026-04-24T22:31:29.198331+00:00",
     "exception": false,
     "start_time": "2026-04-24T22:31:29.184118+00:00",
     "status": "completed"
    },
    "tags": []
   },
   "outputs": [],
   "source": [
    "import pandas as pd"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 3,
   "id": "6fc46b15",
   "metadata": {
    "execution": {
     "iopub.execute_input": "2026-04-24T22:31:29.213219Z",
     "iopub.status.busy": "2026-04-24T22:31:29.212252Z",
     "iopub.status.idle": "2026-04-24T22:31:29.218950Z",
     "shell.execute_reply": "2026-04-24T22:31:29.217962Z"
    },
    "papermill": {
     "duration": 0.015846,
     "end_time": "2026-04-24T22:31:29.220848+00:00",
     "exception": false,
     "start_time": "2026-04-24T22:31:29.205002+00:00",
     "status": "completed"
    },
    "tags": []
   },
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "/kaggle/input/datasets/tandooriwick/black-mamba/KT4_merged.feather\n",
      "/kaggle/input/datasets/tandooriwick/black-mamba/KT3_merged.feather\n",
      "/kaggle/input/datasets/tandooriwick/black-mamba/2012-2013-data-with-predictions-4-final.csv\n"
     ]
    }
   ],
   "source": [
    "import os\n",
    "\n",
    "# This lists every single file in your Kaggle input\n",
    "for dirname, _, filenames in os.walk('/kaggle/input/datasets/tandooriwick/black-mamba'):\n",
    "    for filename in filenames:\n",
    "        print(os.path.join(dirname, filename))"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 4,
   "id": "5a0f7631",
   "metadata": {
    "execution": {
     "iopub.execute_input": "2026-04-24T22:31:29.234863Z",
     "iopub.status.busy": "2026-04-24T22:31:29.234490Z",
     "iopub.status.idle": "2026-04-24T22:32:35.783093Z",
     "shell.execute_reply": "2026-04-24T22:32:35.782003Z"
    },
    "papermill": {
     "duration": 66.564402,
     "end_time": "2026-04-24T22:32:35.791558+00:00",
     "exception": false,
     "start_time": "2026-04-24T22:31:29.227156+00:00",
     "status": "completed"
    },
    "tags": []
   },
   "outputs": [
    {
     "data": {
      "text/html": [
       "<div>\n",
       "<style scoped>\n",
       "    .dataframe tbody tr th:only-of-type {\n",
       "        vertical-align: middle;\n",
       "    }\n",
       "\n",
       "    .dataframe tbody tr th {\n",
       "        vertical-align: top;\n",
       "    }\n",
       "\n",
       "    .dataframe thead th {\n",
       "        text-align: right;\n",
       "    }\n",
       "</style>\n",
       "<table border=\"1\" class=\"dataframe\">\n",
       "  <thead>\n",
       "    <tr style=\"text-align: right;\">\n",
       "      <th></th>\n",
       "      <th>problem_log_id</th>\n",
       "      <th>skill</th>\n",
       "      <th>problem_id</th>\n",
       "      <th>user_id</th>\n",
       "      <th>assignment_id</th>\n",
       "      <th>assistment_id</th>\n",
       "      <th>start_time</th>\n",
       "      <th>end_time</th>\n",
       "      <th>problem_type</th>\n",
       "      <th>original</th>\n",
       "      <th>...</th>\n",
       "      <th>overlap_time</th>\n",
       "      <th>template_id</th>\n",
       "      <th>answer_id</th>\n",
       "      <th>answer_text</th>\n",
       "      <th>first_action</th>\n",
       "      <th>problemlogid</th>\n",
       "      <th>Average_confidence(FRUSTRATED)</th>\n",
       "      <th>Average_confidence(CONFUSED)</th>\n",
       "      <th>Average_confidence(CONCENTRATING)</th>\n",
       "      <th>Average_confidence(BORED)</th>\n",
       "    </tr>\n",
       "  </thead>\n",
       "  <tbody>\n",
       "    <tr>\n",
       "      <th>0</th>\n",
       "      <td>137792159</td>\n",
       "      <td>NaN</td>\n",
       "      <td>557460</td>\n",
       "      <td>61394</td>\n",
       "      <td>565736</td>\n",
       "      <td>341511</td>\n",
       "      <td>2012-09-28 15:11:27</td>\n",
       "      <td>2012-09-28 15:11:36.856</td>\n",
       "      <td>choose_1</td>\n",
       "      <td>1</td>\n",
       "      <td>...</td>\n",
       "      <td>9852</td>\n",
       "      <td>341511</td>\n",
       "      <td>NaN</td>\n",
       "      <td>she</td>\n",
       "      <td>0</td>\n",
       "      <td>137792159</td>\n",
       "      <td>0.361323</td>\n",
       "      <td>0.0</td>\n",
       "      <td>0.336529</td>\n",
       "      <td>0.000000</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>1</th>\n",
       "      <td>138083797</td>\n",
       "      <td>Rounding</td>\n",
       "      <td>365981</td>\n",
       "      <td>61394</td>\n",
       "      <td>573819</td>\n",
       "      <td>204043</td>\n",
       "      <td>2012-10-09 11:01:52</td>\n",
       "      <td>2012-10-09 11:02:13.182</td>\n",
       "      <td>algebra</td>\n",
       "      <td>1</td>\n",
       "      <td>...</td>\n",
       "      <td>21175</td>\n",
       "      <td>204043</td>\n",
       "      <td>NaN</td>\n",
       "      <td>74.29</td>\n",
       "      <td>0</td>\n",
       "      <td>138083797</td>\n",
       "      <td>0.361323</td>\n",
       "      <td>0.0</td>\n",
       "      <td>0.766925</td>\n",
       "      <td>0.000000</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>2</th>\n",
       "      <td>142332619</td>\n",
       "      <td>Multiplication and Division Integers</td>\n",
       "      <td>426415</td>\n",
       "      <td>61394</td>\n",
       "      <td>734130</td>\n",
       "      <td>247525</td>\n",
       "      <td>2013-03-07 10:53:20</td>\n",
       "      <td>2013-03-07 10:53:28.661</td>\n",
       "      <td>algebra</td>\n",
       "      <td>1</td>\n",
       "      <td>...</td>\n",
       "      <td>8645</td>\n",
       "      <td>247525</td>\n",
       "      <td>NaN</td>\n",
       "      <td>00</td>\n",
       "      <td>0</td>\n",
       "      <td>142332619</td>\n",
       "      <td>0.361323</td>\n",
       "      <td>0.0</td>\n",
       "      <td>0.766925</td>\n",
       "      <td>0.442968</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>3</th>\n",
       "      <td>145939397</td>\n",
       "      <td>Proportion</td>\n",
       "      <td>86686</td>\n",
       "      <td>61394</td>\n",
       "      <td>821352</td>\n",
       "      <td>48081</td>\n",
       "      <td>2013-08-20 19:54:56</td>\n",
       "      <td>2013-08-20 19:55:21.753</td>\n",
       "      <td>algebra</td>\n",
       "      <td>1</td>\n",
       "      <td>...</td>\n",
       "      <td>25728</td>\n",
       "      <td>46362</td>\n",
       "      <td>NaN</td>\n",
       "      <td>3.8</td>\n",
       "      <td>0</td>\n",
       "      <td>145939397</td>\n",
       "      <td>0.775000</td>\n",
       "      <td>0.0</td>\n",
       "      <td>0.766925</td>\n",
       "      <td>0.912281</td>\n",
       "    </tr>\n",
       "    <tr>\n",
       "      <th>4</th>\n",
       "      <td>137111284</td>\n",
       "      <td>NaN</td>\n",
       "      <td>399669</td>\n",
       "      <td>76592</td>\n",
       "      <td>557216</td>\n",
       "      <td>227869</td>\n",
       "      <td>2012-09-10 17:20:10</td>\n",
       "      <td>2012-09-10 17:24:56.579</td>\n",
       "      <td>choose_1</td>\n",
       "      <td>1</td>\n",
       "      <td>...</td>\n",
       "      <td>286578</td>\n",
       "      <td>227869</td>\n",
       "      <td>NaN</td>\n",
       "      <td>C (wr - 1)(wr + 1)</td>\n",
       "      <td>0</td>\n",
       "      <td>137111284</td>\n",
       "      <td>0.361323</td>\n",
       "      <td>0.0</td>\n",
       "      <td>0.766925</td>\n",
       "      <td>0.000000</td>\n",
       "    </tr>\n",
       "  </tbody>\n",
       "</table>\n",
       "<p>5 rows × 35 columns</p>\n",
       "</div>"
      ],
      "text/plain": [
       "   problem_log_id                                 skill  problem_id  user_id  \\\n",
       "0       137792159                                   NaN      557460    61394   \n",
       "1       138083797                              Rounding      365981    61394   \n",
       "2       142332619  Multiplication and Division Integers      426415    61394   \n",
       "3       145939397                            Proportion       86686    61394   \n",
       "4       137111284                                   NaN      399669    76592   \n",
       "\n",
       "   assignment_id  assistment_id           start_time                 end_time  \\\n",
       "0         565736         341511  2012-09-28 15:11:27  2012-09-28 15:11:36.856   \n",
       "1         573819         204043  2012-10-09 11:01:52  2012-10-09 11:02:13.182   \n",
       "2         734130         247525  2013-03-07 10:53:20  2013-03-07 10:53:28.661   \n",
       "3         821352          48081  2013-08-20 19:54:56  2013-08-20 19:55:21.753   \n",
       "4         557216         227869  2012-09-10 17:20:10  2012-09-10 17:24:56.579   \n",
       "\n",
       "  problem_type  original  ...  overlap_time  template_id  answer_id  \\\n",
       "0     choose_1         1  ...          9852       341511        NaN   \n",
       "1      algebra         1  ...         21175       204043        NaN   \n",
       "2      algebra         1  ...          8645       247525        NaN   \n",
       "3      algebra         1  ...         25728        46362        NaN   \n",
       "4     choose_1         1  ...        286578       227869        NaN   \n",
       "\n",
       "          answer_text  first_action  problemlogid  \\\n",
       "0                 she             0     137792159   \n",
       "1               74.29             0     138083797   \n",
       "2                  00             0     142332619   \n",
       "3                 3.8             0     145939397   \n",
       "4  C (wr - 1)(wr + 1)             0     137111284   \n",
       "\n",
       "  Average_confidence(FRUSTRATED)  Average_confidence(CONFUSED)  \\\n",
       "0                       0.361323                           0.0   \n",
       "1                       0.361323                           0.0   \n",
       "2                       0.361323                           0.0   \n",
       "3                       0.775000                           0.0   \n",
       "4                       0.361323                           0.0   \n",
       "\n",
       "   Average_confidence(CONCENTRATING)  Average_confidence(BORED)  \n",
       "0                           0.336529                   0.000000  \n",
       "1                           0.766925                   0.000000  \n",
       "2                           0.766925                   0.442968  \n",
       "3                           0.766925                   0.912281  \n",
       "4                           0.766925                   0.000000  \n",
       "\n",
       "[5 rows x 35 columns]"
      ]
     },
     "execution_count": 4,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "data = pd.read_csv('/kaggle/input/datasets/tandooriwick/black-mamba/2012-2013-data-with-predictions-4-final.csv')\n",
    "data.head()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 5,
   "id": "c7f69844",
   "metadata": {
    "execution": {
     "iopub.execute_input": "2026-04-24T22:32:35.806568Z",
     "iopub.status.busy": "2026-04-24T22:32:35.805677Z",
     "iopub.status.idle": "2026-04-24T22:32:38.448904Z",
     "shell.execute_reply": "2026-04-24T22:32:38.447602Z"
    },
    "papermill": {
     "duration": 2.653053,
     "end_time": "2026-04-24T22:32:38.451001+00:00",
     "exception": false,
     "start_time": "2026-04-24T22:32:35.797948+00:00",
     "status": "completed"
    },
    "tags": []
   },
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "problem_log_id                             0\n",
      "skill                                3493190\n",
      "problem_id                                 0\n",
      "user_id                                    0\n",
      "assignment_id                              0\n",
      "assistment_id                              0\n",
      "start_time                                 0\n",
      "end_time                                   0\n",
      "problem_type                               0\n",
      "original                                   0\n",
      "correct                                    0\n",
      "bottom_hint                            60348\n",
      "hint_count                                 0\n",
      "actions                                    0\n",
      "attempt_count                              0\n",
      "ms_first_response                          0\n",
      "tutor_mode                                 0\n",
      "sequence_id                                0\n",
      "student_class_id                           0\n",
      "position                                   0\n",
      "type                                       0\n",
      "base_sequence_id                           0\n",
      "skill_id                             3411457\n",
      "teacher_id                                 0\n",
      "school_id                                157\n",
      "overlap_time                               0\n",
      "template_id                                0\n",
      "answer_id                            6114995\n",
      "answer_text                           346500\n",
      "first_action                               0\n",
      "problemlogid                               0\n",
      "Average_confidence(FRUSTRATED)             0\n",
      "Average_confidence(CONFUSED)               0\n",
      "Average_confidence(CONCENTRATING)          0\n",
      "Average_confidence(BORED)                  0\n",
      "dtype: int64\n"
     ]
    }
   ],
   "source": [
    "print(data.isnull().sum())"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 6,
   "id": "cd3f0c22",
   "metadata": {
    "execution": {
     "iopub.execute_input": "2026-04-24T22:32:38.467491Z",
     "iopub.status.busy": "2026-04-24T22:32:38.466631Z",
     "iopub.status.idle": "2026-04-24T22:32:38.818862Z",
     "shell.execute_reply": "2026-04-24T22:32:38.817752Z"
    },
    "papermill": {
     "duration": 0.363272,
     "end_time": "2026-04-24T22:32:38.820929+00:00",
     "exception": false,
     "start_time": "2026-04-24T22:32:38.457657+00:00",
     "status": "completed"
    },
    "tags": []
   },
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "skill\n",
      "Equation Solving Two or Fewer Steps         192976\n",
      "Addition and Subtraction Integers           151061\n",
      "Addition and Subtraction Fractions          146992\n",
      "Conversion of Fraction Decimals Percents     98629\n",
      "Multiplication and Division Integers         84291\n",
      "                                             ...  \n",
      "Properties of Numbers                           14\n",
      "Recognize Quadratic Pattern                      6\n",
      "Combinatorics                                    4\n",
      "Co-ordinate Points                               3\n",
      "Rotational Symmetry                              1\n",
      "Name: count, Length: 198, dtype: int64\n"
     ]
    }
   ],
   "source": [
    "print(data['skill'].value_counts())"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 7,
   "id": "57edbd83",
   "metadata": {
    "execution": {
     "iopub.execute_input": "2026-04-24T22:32:38.836010Z",
     "iopub.status.busy": "2026-04-24T22:32:38.835633Z",
     "iopub.status.idle": "2026-04-24T22:32:40.152522Z",
     "shell.execute_reply": "2026-04-24T22:32:40.151738Z"
    },
    "papermill": {
     "duration": 1.327011,
     "end_time": "2026-04-24T22:32:40.154676+00:00",
     "exception": false,
     "start_time": "2026-04-24T22:32:38.827665+00:00",
     "status": "completed"
    },
    "tags": []
   },
   "outputs": [],
   "source": [
    "\n",
    "data = data.dropna(subset=['skill'])\n",
    "\n",
    "data['skill'] = data['skill'].fillna('Unknown')"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 8,
   "id": "03520303",
   "metadata": {
    "execution": {
     "iopub.execute_input": "2026-04-24T22:32:40.169366Z",
     "iopub.status.busy": "2026-04-24T22:32:40.169035Z",
     "iopub.status.idle": "2026-04-24T22:32:42.845556Z",
     "shell.execute_reply": "2026-04-24T22:32:42.844376Z"
    },
    "papermill": {
     "duration": 2.686466,
     "end_time": "2026-04-24T22:32:42.847728+00:00",
     "exception": false,
     "start_time": "2026-04-24T22:32:40.161262+00:00",
     "status": "completed"
    },
    "tags": []
   },
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Timestamps converted successfully!\n",
      "           start_time                end_time  duration\n",
      "1 2012-10-09 11:01:52 2012-10-09 11:02:13.182    21.182\n",
      "2 2013-03-07 10:53:20 2013-03-07 10:53:28.661     8.661\n",
      "3 2013-08-20 19:54:56 2013-08-20 19:55:21.753    25.753\n",
      "5 2012-12-12 21:00:55 2012-12-12 21:01:07.536    12.536\n",
      "7 2012-10-16 10:30:54 2012-10-16 10:31:55.445    61.445\n"
     ]
    }
   ],
   "source": [
    "\n",
    "data['start_time'] = pd.to_datetime(data['start_time'], format='mixed')\n",
    "data['end_time'] = pd.to_datetime(data['end_time'], format='mixed')\n",
    "\n",
    "\n",
    "data['duration'] = (data['end_time'] - data['start_time']).dt.total_seconds()\n",
    "\n",
    "print(\"Timestamps converted successfully!\")\n",
    "print(data[['start_time', 'end_time', 'duration']].head())"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 9,
   "id": "9bc95555",
   "metadata": {
    "execution": {
     "iopub.execute_input": "2026-04-24T22:32:42.863598Z",
     "iopub.status.busy": "2026-04-24T22:32:42.862826Z",
     "iopub.status.idle": "2026-04-24T22:32:42.986553Z",
     "shell.execute_reply": "2026-04-24T22:32:42.985774Z"
    },
    "papermill": {
     "duration": 0.133791,
     "end_time": "2026-04-24T22:32:42.988732+00:00",
     "exception": false,
     "start_time": "2026-04-24T22:32:42.854941+00:00",
     "status": "completed"
    },
    "tags": []
   },
   "outputs": [],
   "source": [
    "\n",
    "cols_to_keep = ['user_id', 'skill', 'problem_id', 'duration', 'problem_type']\n",
    "data_cleaned = data[cols_to_keep]"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 10,
   "id": "61c7eeeb",
   "metadata": {
    "execution": {
     "iopub.execute_input": "2026-04-24T22:32:43.003632Z",
     "iopub.status.busy": "2026-04-24T22:32:43.003298Z",
     "iopub.status.idle": "2026-04-24T22:32:44.343605Z",
     "shell.execute_reply": "2026-04-24T22:32:44.342383Z"
    },
    "papermill": {
     "duration": 1.350393,
     "end_time": "2026-04-24T22:32:44.345754+00:00",
     "exception": false,
     "start_time": "2026-04-24T22:32:42.995361+00:00",
     "status": "completed"
    },
    "tags": []
   },
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Cleaned data shape: (2630080, 5)\n"
     ]
    }
   ],
   "source": [
    "data_cleaned = data_cleaned.drop_duplicates()\n",
    "print(f\"Cleaned data shape: {data_cleaned.shape}\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 11,
   "id": "17e7f1f6",
   "metadata": {
    "execution": {
     "iopub.execute_input": "2026-04-24T22:32:44.361147Z",
     "iopub.status.busy": "2026-04-24T22:32:44.360400Z",
     "iopub.status.idle": "2026-04-24T22:32:44.409041Z",
     "shell.execute_reply": "2026-04-24T22:32:44.407944Z"
    },
    "papermill": {
     "duration": 0.058475,
     "end_time": "2026-04-24T22:32:44.410997+00:00",
     "exception": false,
     "start_time": "2026-04-24T22:32:44.352522+00:00",
     "status": "completed"
    },
    "tags": []
   },
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "correct\n",
      "1.00    6.962708e-01\n",
      "0.00    3.036493e-01\n",
      "0.75    4.562599e-05\n",
      "0.50    1.596910e-05\n",
      "0.25    9.505414e-06\n",
      "0.60    7.604331e-06\n",
      "0.65    7.604331e-07\n",
      "0.95    3.802166e-07\n",
      "Name: proportion, dtype: float64\n"
     ]
    }
   ],
   "source": [
    "print(data['correct'].value_counts(normalize=True))"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 12,
   "id": "8eda1058",
   "metadata": {
    "execution": {
     "iopub.execute_input": "2026-04-24T22:32:44.426860Z",
     "iopub.status.busy": "2026-04-24T22:32:44.426120Z",
     "iopub.status.idle": "2026-04-24T22:32:44.711839Z",
     "shell.execute_reply": "2026-04-24T22:32:44.710621Z"
    },
    "papermill": {
     "duration": 0.295833,
     "end_time": "2026-04-24T22:32:44.713810+00:00",
     "exception": false,
     "start_time": "2026-04-24T22:32:44.417977+00:00",
     "status": "completed"
    },
    "tags": []
   },
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Top 5 Hardest Skills:\n",
      "skill\n",
      "Combinatorics                     0.000000\n",
      "Recognize Quadratic Pattern       0.000000\n",
      "Line Symmetry                     0.107595\n",
      "Division Mixed Fractions          0.170697\n",
      "Multiplication Mixed Fractions    0.190722\n",
      "Name: correct, dtype: float64\n"
     ]
    }
   ],
   "source": [
    "skill_difficulty = data.groupby('skill')['correct'].mean().sort_values()\n",
    "print(\"Top 5 Hardest Skills:\")\n",
    "print(skill_difficulty.head(5))"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 13,
   "id": "5fe0c041",
   "metadata": {
    "execution": {
     "iopub.execute_input": "2026-04-24T22:32:44.729660Z",
     "iopub.status.busy": "2026-04-24T22:32:44.728756Z",
     "iopub.status.idle": "2026-04-24T22:32:45.023373Z",
     "shell.execute_reply": "2026-04-24T22:32:45.022321Z"
    },
    "papermill": {
     "duration": 0.304779,
     "end_time": "2026-04-24T22:32:45.025337+00:00",
     "exception": false,
     "start_time": "2026-04-24T22:32:44.720558+00:00",
     "status": "completed"
    },
    "tags": []
   },
   "outputs": [
    {
     "data": {
      "image/png": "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zSrzOykPy9ATkSnIhDDSTG4iIrIYWVlZ8PX1xccff4z3339f6nCIiIjoLs4BIyKycvevY6ShmePUpUsX8wZDREREj8Q5YEREVi42NhYrVqxA79694eHhgb///hs//vgjevTogQ4dOkgdHhEREd2HCRgRkZVr1qwZHB0d8dlnnyE7O1tbmOPjjz+WOjQiIiJ6AOeAERERERERmQnngBEREREREZkJEzAiIiIiIiIzsbs5YGq1Gjdu3ICnp2eFFiglIiIiIiLbJIRATk4OQkJCIJebp2/K7hKwGzduIDQ0VOowiIiIiIjIQly9ehXVq1c3y7XsLgHz9PQEUNrIXl5eEkdDRERERERSyc7ORmhoqDZHMAe7S8A0ww69vLyYgBERERERkVmnJrEIBxERERERkZkwASMiIiIiIjITJmBERERERERmwgSMiIiIiIjITJiAERERERERmQkTMCIiIiIiIjNhAkZERERERGQmTMCIiIiIiIjMhAkYERERERGRmTABIyIiIiIiMhNJE7C//voLffr0QUhICGQyGX7++efHHrNnzx60bNkSCoUCdevWxYoVK0weJxERERERkTFImoDl5eUhIiIC8+fPr9D+ly5dwtNPP42nnnoKx48fx8SJE/HKK69g27ZtJo6UiIiIiIio8hylvHivXr3Qq1evCu+/YMEC1KpVC1988QUAoFGjRvj777/x5ZdfIioqylRhEhERERERGYWkCZi+4uLi0K1bN51tUVFRmDhx4kOPKSoqQlFRkfZxdna2qcIzqXOp2Zi66TRcnR3w5YDm8PdQPPaYzLxivLX+BF6KrI5eTYONFktOYQkmrj2OPhEh6NuimsHn2Z1wE3P/PI8Slbrc54e2C8OgtjXKfe5OQQkmxR5H3xbV8GxEiMEx0KMVK9WYsDYeT9bzx+C2Nc167Wu38/H+ptMY1bE2buUVYeHei1ALYdC5woO98EX/CMhkMiNHSUSkS60WmLv9PHacTZM6FJsS7O2C/w1qCQ/Fva+u0385DU8XR7wd1dDg855Py8H7m04hp1Bp8DmcHOR4K6oBOtevavA5LFm3uXuReDMXtau6w9nBOIPnzqXmAACOTesOP3dno5zTmlhVApaamorAwECdbYGBgcjOzkZBQQFcXV3LHDNr1izMmDHDXCGazB8nU3Dkym0AwN8XMiqU+MQl3cKuczeRW6Q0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EREREZEuvRMwDZlMhqeeegqLFy/Gjh07UKtWLaxcudKYsREREREREdkUgxOwa9eu4bPPPkPz5s3Rpk0beHh4YP78+caMjUyI07qIiIiIiMyvQmXo77dw4UKsWbMG+/fvR8OGDTF48GD88ssvqFmzpinis2kyTpwiIiIiIrIreidgH3/8MQYOHIivv/4aERERpoiJTIg5HxERERGRdPROwJKTkyFj1w0REREREZHe9E7AZDIZsrKysHTpUpw9exYAEB4ejpEjR8Lb29voAZLleFTeXZmkXMZ+OSIiIiKyEwatA1anTh18+eWXyMzMRGZmJr788kvUqVMHx44dM0WMZEVY3IOIiIiI6OH07gGbNGkSnn32WSxevBiOjqWHK5VKvPLKK5g4cSL++usvowdJRERERERkC/ROwI4cOaKTfAGAo6Mj3nnnHbRq1cqowREREREREdkSvYcgenl5ITk5ucz2q1evwtPT0yhBERERERER2SK9E7ABAwZg5MiRiI2NxdWrV3H16lWsXbsWr7zyCgYOHGiKGImIiIiIiGyC3kMQ58yZA5lMhqFDh0KpVAIAnJyc8Oqrr+LTTz81eoBERERERES2Qu8EzNnZGV999RVmzZqFpKQkAECdOnXg5uZm9ODIemgKyQuwDCIRERER0cPonYBpuLm5oWnTpsaMhYiIiIiIyKZVOAEbMWJEhfZbtmyZwcEQERERERHZsgonYCtWrEDNmjXRokULCK62S0REREREpLcKJ2CvvvoqfvzxR1y6dAnR0dF4+eWX4efnZ8rYiIiIiIiIbEqFy9DPnz8fKSkpeOedd/Dbb78hNDQU/fv3x7Zt29gjRkREREREVAF6rQOmUCgwcOBAbN++HWfOnEHjxo3x2muvISwsDLm5uaaK0eZJkcAavVqh7PG7EBERERHZO70XYtYeKJdDJpNBCAGVSmXMmMiEZCZOlNgZSkRERET0cHolYEVFRfjxxx/RvXt31K9fH6dOncI333yD5ORkeHh4mCpGIiIiIiIim1DhIhyvvfYa1q5di9DQUIwYMQI//vgj/P39TRkbERERERGRTalwArZgwQLUqFEDtWvXxt69e7F3795y99u4caPRgiMiIiIiIrIlFU7Ahg4dCpmpJxARERERERHZML0WYiYiIiIiIiLDGVwFkeh+srt16FkEkYiIiIjo4ZiAERERERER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2sEuEzAA5f4sX75cu09BQYF47bXXhK+vr3BzcxP9+vUr82W+c+fO5Z7n0qVLQgghhg0bVu7znTt3fmR8mpLZD/4MGzZMu49arRbTpk0TgYGBQqFQiK5du4qEhAS7bY/ly5eXu09MTIzdtIOmBH95P7t3765wO5i7PdauXStatmwpPDw8hLu7uwgPDxczZ86s0M2E//3vf6JGjRrC2dlZtGnTRvzzzz86z8fExDz2NdhTmzzsPXT/tW3tNV+/fl306tVLBAQECCcnJ1G9enUxaNAgce7cucee1xbb42GvSd8EzNrbITk5WXTq1En4+fkJhUIh6tatK95++22d0tL21B4as2bNEtWrVxdubm6iXbt2Yt++fXbZDlOmTBGhoaFCpVLp9frLYwttcv78efH888+LgIAA4ebmJpo1a1amLL09tce7774rAgMDhZOTk6hXr5744osvhFqt1qsdZHcbg4iIiIiIiEzMLueAERERERERSYEJGBERERERkZkwASMiIiIiIjITJmBERERERERmwgSMiIiIiIjITJiAERERERERmQkTMCIiIiIiIjNhAkZERERERGQmTMCIiMhmDR8+HH379pU6DCIiIi1HqQMgIiIyhEwme+TzMTEx+OqrryCEMFNEREREj8cEjIiIrFJKSor237GxsZg+fToSEhK02zw8PODh4SFFaERERA/FIYhERGSVgoKCtD/e3t6QyWQ62zw8PMoMQezSpQtef/11TJw4Eb6+vggMDMTixYuRl5eH6OhoeHp6om7dutiyZYvOtU6fPo1evXrBw8MDgYGBGDJkCDIyMsz8iomIyBYwASMiIruycuVK+Pv749ChQ3j99dfx6quv4qWXXkL79u1x7Ngx9OjRA0OGDEF+fj4AICsrC//5z3/QokULHDlyBFu3bkVaWhr69+8v8SshIiJrxASMiIjsSkREBKZOnYp69ephypQpcHFxgb+/P0aNGoV69eph+vTpuHXrFk6ePAkA+Oabb9CiRQvMnDkTDRs2RIsWLbBs2TLs3r0b58+fl/jVEBGRteEcMCIisivNmjXT/tvBwQFVqlRB06ZNtdsCAwMBADdv3gQAnDhxArt37y53PllSUhLq169v4oiJiMiWMAEjIiK74uTkpPNYJpPpbNNUV1Sr1QCA3Nxc9OnTB7Nnzy5zruDgYBNGSkREtogJGBER0SO0bNkSP/30E8LCwuDoyD+bRERUOZwDRkRE9Ajjxo1DZmYmBg4ciMOHDyMpKQnbtm1DdHQ0VCqV1OEREZGVYQJGRET0CCEhIdi/fz9UKhV69OiBpk2bYuLEifDx8YFczj+jRESkH5kQQkgdBBERERERkT3grTsiIiIiIiIzYQJGRERERERkJkzAiIiIiIiIzIQJGBERERERkZkwASMiIiIiIjITJmBERERERERmwgSMiIiIiIjITJiAERERERERmQkTMCIiIiIiIjNhAkZERERERGQmTMCIiIiIiIjM5P8BZxayXckKpAsAAAAASUVORK5CYII=\n",
      "text/plain": [
       "<Figure size 1000x500 with 1 Axes>"
      ]
     },
     "metadata": {},
     "output_type": "display_data"
    }
   ],
   "source": [
    "import matplotlib.pyplot as plt\n",
    "\n",
    "student_id = data['user_id'].iloc[0] \n",
    "student_data = data[data['user_id'] == student_id].sort_values('start_time')\n",
    "\n",
    "plt.figure(figsize=(10, 5))\n",
    "plt.plot(student_data['start_time'], student_data['correct'].rolling(window=5).mean())\n",
    "plt.title(f\"Learning Curve for Student {student_id}\")\n",
    "plt.xlabel(\"Time\")\n",
    "plt.ylabel(\"Moving Average Score\")\n",
    "plt.show()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 14,
   "id": "be2e2a1f",
   "metadata": {
    "execution": {
     "iopub.execute_input": "2026-04-24T22:32:45.047267Z",
     "iopub.status.busy": "2026-04-24T22:32:45.046602Z",
     "iopub.status.idle": "2026-04-24T22:32:45.051975Z",
     "shell.execute_reply": "2026-04-24T22:32:45.050997Z"
    },
    "papermill": {
     "duration": 0.01922,
     "end_time": "2026-04-24T22:32:45.053955+00:00",
     "exception": false,
     "start_time": "2026-04-24T22:32:45.034735+00:00",
     "status": "completed"
    },
    "tags": []
   },
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "['user_id', 'skill', 'problem_id', 'duration', 'problem_type']\n"
     ]
    }
   ],
   "source": [
    "print(data_cleaned.columns.tolist())"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 15,
   "id": "b8c73fa2",
   "metadata": {
    "execution": {
     "iopub.execute_input": "2026-04-24T22:32:45.072800Z",
     "iopub.status.busy": "2026-04-24T22:32:45.071436Z",
     "iopub.status.idle": "2026-04-24T22:32:51.241339Z",
     "shell.execute_reply": "2026-04-24T22:32:51.240420Z"
    },
    "papermill": {
     "duration": 6.181875,
     "end_time": "2026-04-24T22:32:51.243495+00:00",
     "exception": false,
     "start_time": "2026-04-24T22:32:45.061620+00:00",
     "status": "completed"
    },
    "tags": []
   },
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Index(['problem_log_id', 'skill', 'problem_id', 'user_id', 'assignment_id',\n",
      "       'assistment_id', 'start_time', 'end_time', 'problem_type', 'original',\n",
      "       'correct', 'bottom_hint', 'hint_count', 'actions', 'attempt_count',\n",
      "       'ms_first_response', 'tutor_mode', 'sequence_id', 'student_class_id',\n",
      "       'position', 'type', 'base_sequence_id', 'skill_id', 'teacher_id',\n",
      "       'school_id', 'overlap_time', 'template_id', 'answer_id', 'answer_text',\n",
      "       'first_action', 'problemlogid', 'Average_confidence(FRUSTRATED)',\n",
      "       'Average_confidence(CONFUSED)', 'Average_confidence(CONCENTRATING)',\n",
      "       'Average_confidence(BORED)', 'duration'],\n",
      "      dtype='object')\n",
      "problem_log_id                       2630080\n",
      "skill                                    198\n",
      "problem_id                             50988\n",
      "user_id                                28834\n",
      "assignment_id                         169748\n",
      "assistment_id                          45400\n",
      "start_time                           2311809\n",
      "end_time                             2629720\n",
      "problem_type                               6\n",
      "original                                   2\n",
      "correct                                    8\n",
      "bottom_hint                                2\n",
      "hint_count                                11\n",
      "actions                              2630080\n",
      "attempt_count                             30\n",
      "ms_first_response                     280235\n",
      "tutor_mode                                 2\n",
      "sequence_id                           102918\n",
      "student_class_id                        1609\n",
      "position                                6740\n",
      "type                                       7\n",
      "base_sequence_id                      102104\n",
      "skill_id                                 245\n",
      "teacher_id                               780\n",
      "school_id                                400\n",
      "overlap_time                          281149\n",
      "template_id                            11367\n",
      "answer_id                               1767\n",
      "answer_text                           107100\n",
      "first_action                               3\n",
      "problemlogid                         2630080\n",
      "Average_confidence(FRUSTRATED)           663\n",
      "Average_confidence(CONFUSED)            1878\n",
      "Average_confidence(CONCENTRATING)        690\n",
      "Average_confidence(BORED)               8189\n",
      "duration                              394437\n",
      "dtype: int64\n"
     ]
    }
   ],
   "source": [
    "print(data.columns)\n",
    "\n",
    "print(data.nunique())"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 16,
   "id": "e9d7f1e4",
   "metadata": {
    "execution": {
     "iopub.execute_input": "2026-04-24T22:32:51.260613Z",
     "iopub.status.busy": "2026-04-24T22:32:51.260275Z",
     "iopub.status.idle": "2026-04-24T22:32:54.212847Z",
     "shell.execute_reply": "2026-04-24T22:32:54.211787Z"
    },
    "papermill": {
     "duration": 2.963508,
     "end_time": "2026-04-24T22:32:54.214853+00:00",
     "exception": false,
     "start_time": "2026-04-24T22:32:51.251345+00:00",
     "status": "completed"
    },
    "tags": []
   },
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Text data has been converted to numbers!\n"
     ]
    }
   ],
   "source": [
    "from sklearn.preprocessing import LabelEncoder\n",
    "\n",
    "le = LabelEncoder()\n",
    "\n",
    "\n",
    "data_cleaned['skill_id'] = le.fit_transform(data_cleaned['skill'])\n",
    "data_cleaned['type_id'] = le.fit_transform(data_cleaned['problem_type'])\n",
    "\n",
    "print(\"Text data has been converted to numbers!\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 17,
   "id": "b64ebbb7",
   "metadata": {
    "execution": {
     "iopub.execute_input": "2026-04-24T22:32:54.232818Z",
     "iopub.status.busy": "2026-04-24T22:32:54.231496Z",
     "iopub.status.idle": "2026-04-24T22:32:54.718729Z",
     "shell.execute_reply": "2026-04-24T22:32:54.717733Z"
    },
    "papermill": {
     "duration": 0.498356,
     "end_time": "2026-04-24T22:32:54.720931+00:00",
     "exception": false,
     "start_time": "2026-04-24T22:32:54.222575+00:00",
     "status": "completed"
    },
    "tags": []
   },
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Columns successfully added: ['user_id', 'skill', 'skill_id', 'problem_id', 'duration', 'problem_type', 'correct', 'hint_count', 'attempt_count', 'ms_first_response']\n"
     ]
    }
   ],
   "source": [
    "\n",
    "cols_to_keep = [\n",
    "    'user_id', 'skill', 'skill_id', 'problem_id', 'duration', \n",
    "    'problem_type', 'correct', 'hint_count', 'attempt_count', 'ms_first_response'\n",
    "]\n",
    "\n",
    "data_cleaned = data[cols_to_keep].copy()\n",
    "\n",
    "print(\"Columns successfully added:\", data_cleaned.columns.tolist())"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 18,
   "id": "3ac1d4d8",
   "metadata": {
    "execution": {
     "iopub.execute_input": "2026-04-24T22:32:54.738861Z",
     "iopub.status.busy": "2026-04-24T22:32:54.738475Z",
     "iopub.status.idle": "2026-04-24T22:33:18.002254Z",
     "shell.execute_reply": "2026-04-24T22:33:18.001258Z"
    },
    "papermill": {
     "duration": 23.275121,
     "end_time": "2026-04-24T22:33:18.004275+00:00",
     "exception": false,
     "start_time": "2026-04-24T22:32:54.729154+00:00",
     "status": "completed"
    },
    "tags": []
   },
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Model trained successfully on a 10% sample!\n"
     ]
    }
   ],
   "source": [
    "# 1.\n",
    "from sklearn.model_selection import train_test_split\n",
    "from sklearn.ensemble import RandomForestRegressor\n",
    "from sklearn.metrics import mean_squared_error\n",
    "\n",
    "# 2.\n",
    "features = ['skill_id', 'user_id', 'duration', 'hint_count', 'attempt_count', 'ms_first_response']\n",
    "X = data_cleaned[features].fillna(0)\n",
    "y = data_cleaned['correct']\n",
    "\n",
    "# 3. \n",
    "X_train, X_test, y_train, y_test = train_test_split(X, y, train_size=0.1, random_state=42)\n",
    "\n",
    "# 4. \n",
    "model = RandomForestRegressor(n_estimators=50, max_depth=10, n_jobs=-1, random_state=42)\n",
    "model.fit(X_train, y_train)\n",
    "\n",
    "print(\"Model trained successfully on a 10% sample!\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 19,
   "id": "63587bc8",
   "metadata": {
    "execution": {
     "iopub.execute_input": "2026-04-24T22:33:18.022055Z",
     "iopub.status.busy": "2026-04-24T22:33:18.021542Z",
     "iopub.status.idle": "2026-04-24T22:33:27.698151Z",
     "shell.execute_reply": "2026-04-24T22:33:27.697060Z"
    },
    "papermill": {
     "duration": 9.687909,
     "end_time": "2026-04-24T22:33:27.700136+00:00",
     "exception": false,
     "start_time": "2026-04-24T22:33:18.012227+00:00",
     "status": "completed"
    },
    "tags": []
   },
   "outputs": [
    {
     "data": {
      "image/png": "iVBORw0KGgoAAAANSUhEUgAAA04AAAIjCAYAAAA0vUuxAAAAOnRFWHRTb2Z0d2FyZQBNYXRwbG90bGliIHZlcnNpb24zLjEwLjAsIGh0dHBzOi8vbWF0cGxvdGxpYi5vcmcvlHJYcgAAAAlwSFlzAAAPYQAAD2EBqD+naQAA8NlJREFUeJzs3XecHGX9wPHPlN3Zdnv9LpfkkkshISGEFkIHKRoBQUSkWSgioCBK0R+INAWCDVBAIihFQQEBFQRBpYj0ZqipJCH9cn1v2+zOzPP7Y5ILxyW5JCSZvcv3/Xrd626e2fLd27m9+c7zPN9HU0ophBBCCCGEEEKslx50AEIIIYQQQghR6iRxEkIIIYQQQoh+SOIkhBBCCCGEEP2QxEkIIYQQQggh+iGJkxBCCCGEEEL0QxInIYQQQgghhOiHJE5CCCGEEEII0Q9JnIQQQgghhBCiH5I4CSGEEEIIIUQ/JHESQoj10DSNK6+8MugwAvepT32KT33qUz3bixYtQtM07rrrrsBi+riPx1jKrrzySjRNCzqMQP3sZz9j9OjRGIbBrrvuGnQ4QgixUSRxEkJsE7/+9a/RNI299tprsx9j+fLlXHnllcycOXPLBVbinn32WTRN6/kKhUKMHj2ar33tayxYsCDo8DbJiy++yJVXXklnZ2dgMRQKBX75y1+y2267kUwmqaioYKedduLMM89k9uzZJRXrJ7Gpfyt33XVXr+MsEokwbtw4zj33XJqbm7dobP/85z/5/ve/z3777cedd97Jtddeu0UfXwghthYz6ACEENuHe++9l6amJl599VXmz5/P2LFjN/kxli9fzlVXXUVTU9N2d5X6vPPOY88996RYLPLmm29y22238dhjj/HOO+8wdOjQbRrLyJEjyeVyhEKhTbrfiy++yFVXXcWpp55KRUXF1gmuH1/84hf5xz/+wUknncQ3vvENisUis2fP5u9//zv77rsvO+64Y8nE+kls7t/Kj370I0aNGkU+n+f555/n1ltv5fHHH+fdd98lFottkdiefvppdF3nd7/7HeFweIs8phBCbAuSOAkhtrqFCxfy4osv8vDDD3PWWWdx7733csUVVwQd1oBywAEHcNxxxwFw2mmnMW7cOM477zzuvvtuLrnkknXeJ5PJEI/Ht3gsa3okBprXXnuNv//971xzzTX84Ac/6LXv5ptvHrC9S1vS4YcfzpQpUwA444wzqK6u5vrrr+dvf/sbJ5100id67Gw2SywWY9WqVUSj0S2WNCmlyOfzRKPRLfJ4QgixPjJUTwix1d17771UVlZy5JFHctxxx3Hvvfeu83adnZ2cf/75NDU1YVkWw4cP52tf+xqtra08++yz7LnnnoCfOKwZUrRmnk1TUxOnnnpqn8f8+NyXQqHA5Zdfzh577EF5eTnxeJwDDjiAZ555ZpNfV3NzM6ZpctVVV/XZN2fOHDRN4+abbwagWCxy1VVXscMOOxCJRKiurmb//ffnX//61yY/L8AhhxwC+EkprJ038/7773PyySdTWVnJ/vvv33P7e+65hz322INoNEpVVRUnnngiS5Ys6fO4t912G2PGjCEajTJ16lT++9//9rnN+uY4zZ49m+OPP57a2lqi0Sjjx4/n0ksv7Ynve9/7HgCjRo3qef8WLVq0VWJclw8++ACA/fbbr88+wzCorq7uN9YNze9a15y4559/nj333JNIJMKYMWP4zW9+s974Nub1f+pTn2LSpEm8//77HHzwwcRiMYYNG8ZPf/rTntv097eyKT5+nG1qnG+88QYHHnggsViMH/zgB2iaxp133kkmk+kTl+M4/PjHP2bMmDFYlkVTUxM/+MEPsG2712M3NTXxuc99jieffJIpU6YQjUb5zW9+0zOs9YEHHuCqq65i2LBhlJWVcdxxx9HV1YVt23z3u9+lrq6ORCLBaaed1uex77zzTg455BDq6uqwLIuJEydy66239vm9rInh+eefZ+rUqUQiEUaPHs3vf//7Prfd0OfaGrZtc8UVVzB27Fgsy6KxsZHvf//7feITQgRLepyEEFvdvffey7HHHks4HOakk07i1ltv5bXXXus5uQNIp9MccMABzJo1i9NPP53dd9+d1tZWHnnkEZYuXcqECRP40Y9+xOWXX86ZZ57JAQccAMC+++67SbGkUil++9vf9gzV6u7u5ne/+x3Tpk3j1Vdf3aRhTfX19Rx00EE88MADfXrQ7r//fgzD4Etf+hLgn4xPnz6dM844g6lTp5JKpXj99dd58803+fSnP71JrwHWJgFrTvbX+NKXvsQOO+zAtddei1IKgGuuuYbLLruM448/njPOOIOWlhZuuukmDjzwQP73v//1DEX73e9+x1lnncW+++7Ld7/7XRYsWMDRRx9NVVUVjY2NG4zn7bff5oADDiAUCnHmmWfS1NTEBx98wKOPPso111zDsccey9y5c/nTn/7EDTfcQE1NDQC1tbXbLMaRI0cC/vG43377YZrr/he4oVhbWlo2+Bwf9c477/CZz3yG2tparrzyShzH4YorrqC+vr7PbTf29QN0dHTw2c9+lmOPPZbjjz+eBx98kP/7v/9j55135vDDD99ifyvQ9zjblDjb2to4/PDDOfHEE/nKV75CfX09U6ZM4bbbbuPVV1/lt7/9ba+4zjjjDO6++26OO+44LrzwQl555RWmT5/OrFmz+Mtf/tIrrjlz5nDSSSdx1lln8Y1vfIPx48f37Js+fTrRaJSLL76Y+fPnc9NNNxEKhdB1nY6ODq688kpefvll7rrrLkaNGsXll1/ec99bb72VnXbaiaOPPhrTNHn00Uf51re+hed5nHPOOb1imD9/Pscddxxf//rXOeWUU7jjjjs49dRT2WOPPdhpp52A/j/Xampq8DyPo48+mueff54zzzyTCRMm8M4773DDDTcwd+5c/vrXv27y+yaE2EqUEEJsRa+//roC1L/+9S+llFKe56nhw4er73znO71ud/nllytAPfzww30ew/M8pZRSr732mgLUnXfe2ec2I0eOVKecckqf9oMOOkgddNBBPduO4yjbtnvdpqOjQ9XX16vTTz+9Vzugrrjiig2+vt/85jcKUO+8806v9okTJ6pDDjmkZ3uXXXZRRx555AYfa12eeeYZBag77rhDtbS0qOXLl6vHHntMNTU1KU3T1GuvvaaUUuqKK65QgDrppJN63X/RokXKMAx1zTXX9Gp/5513lGmaPe2FQkHV1dWpXXfdtdfv57bbblNAr9/hwoUL+7wPBx54oCorK1Mffvhhr+dZ894ppdTPfvYzBaiFCxdu9RjXxfM8ddBBBylA1dfXq5NOOkndcsstfWLeUKzreu1rfPx4OeaYY1QkEun1+O+//74yDEN99N/vxr5+pVRP/L///e972mzbVkOGDFFf/OIXe9o29LeyLnfeeacC1L///W/V0tKilixZou677z5VXV2totGoWrp06WbFOWPGjD7Pdcopp6h4PN6rbebMmQpQZ5xxRq/2iy66SAHq6aef7mkbOXKkAtQTTzzR67Zr/lYmTZqkCoVCT/tJJ52kNE1Thx9+eK/b77PPPmrkyJG92rLZbJ94p02bpkaPHt2rbU0Mzz33XE/bqlWrlGVZ6sILL+xp25jPtT/84Q9K13X13//+t9f+GTNmKEC98MILfe4rhAiGDNUTQmxV9957L/X19Rx88MGAP5zphBNO4L777sN13Z7bPfTQQ+yyyy584Qtf6PMYW7J0s2EYPXMrPM+jvb0dx3GYMmUKb7755iY/3rHHHotpmtx///09be+++y7vv/8+J5xwQk9bRUUF7733HvPmzdusuE8//XRqa2sZOnQoRx55JJlMhrvvvrtnPsoaZ599dq/thx9+GM/zOP7442ltbe35GjJkCDvssEPPEMXXX3+dVatWcfbZZ/eae3LqqadSXl6+wdhaWlp47rnnOP300xkxYkSvfRvz3m2LGNfE8uSTT3L11VdTWVnJn/70J8455xxGjhzJCSecsEXnOLmuy5NPPskxxxzT63cyYcIEpk2b1uu2G/v610gkEnzlK1/p2Q6Hw0ydOnWLVFk87LDDqK2tpbGxkRNPPJFEIsFf/vIXhg0btslxWpbFaaedtlHP+/jjjwNwwQUX9Gq/8MILAXjsscd6tY8aNarP73GNr33ta70Kl+y1114opTj99NN73W6vvfZiyZIlOI7T0/bReVJdXV20trZy0EEHsWDBArq6unrdf+LEiT29eeD3SI4fP77X+7Axn2t//vOfmTBhAjvuuGOv3+uaYZKbM4xYCLF1yFA9IcRW47ou9913HwcffHCvORJ77bUXv/jFL3jqqaf4zGc+A/hDgr74xS9uk7juvvtufvGLXzB79myKxWJP+6hRozb5sWpqajj00EN54IEH+PGPfwz4w/RM0+TYY4/tud2PfvQjPv/5zzNu3DgmTZrEZz/7Wb761a8yefLkjXqeyy+/nAMOOADDMKipqWHChAnrHGr28dcwb948lFLssMMO63zcNSeYH374IUCf260pf74ha04UJ02atFGv5eO2RYxrWJbFpZdeyqWXXsqKFSv4z3/+wy9/+UseeOABQqEQ99xzz2a9ho9raWkhl8ut8zWNHz++J1GAjX/9awwfPrxPQlpZWcnbb7/9ieO+5ZZbGDduHKZpUl9fz/jx49F1fbPiHDZs2EYXgPjwww/Rdb1Ptc0hQ4ZQUVHR896vsaG/1Y8n72uS6o8P5SwvL8fzPLq6unqGIr7wwgtcccUVvPTSS2Sz2V637+rq6pWgf/x5wH8fOjo6erY35nNt3rx5zJo1q2fY6setWrVqg/cXQmw7kjgJIbaap59+mhUrVnDfffdx33339dl/77339iROn9T6ejZc18UwjJ7te+65h1NPPZVjjjmG733ve9TV1WEYBtOnT++Zz7GpTjzxRE477TRmzpzJrrvuygMPPMChhx7aMzcG4MADD+SDDz7gb3/7G//85z/57W9/yw033MCMGTM444wz+n2OnXfemcMOO6zf2328spjneWiaxj/+8Y9ev4c1EonERrzCrSuoGBsaGjjxxBP54he/yE477cQDDzzAXXfdtd65T7Dh42xzberrX9dtgJ45bZ/E1KlT+/Ribm6cm1PlbmN7lzf02Ov7/fT3e/vggw849NBD2XHHHbn++utpbGwkHA7z+OOPc8MNN+B53iY93sbyPI+dd96Z66+/fp37+5u7J4TYdiRxEkJsNffeey91dXXccsstffY9/PDD/OUvf2HGjBlEo1HGjBnDu+++u8HH29BJVWVl5TqHWn344Ye9eiMefPBBRo8ezcMPP9zr8T5JefRjjjmGs846q2e43ty5c9dZIryqqorTTjuN0047jXQ6zYEHHsiVV165UYnT5hozZgxKKUaNGsW4cePWe7s1hRPmzZvXM0QI/GqACxcuZJdddlnvfdf8fjf3/dsWMW5IKBRi8uTJzJs3r2fo2fpiraysBOhzrH28R2RNZcF1Dc2cM2dOr+2Nff2bYksOb11ja8S5xsiRI/E8j3nz5jFhwoSe9ubmZjo7O3ve+63p0UcfxbZtHnnkkV69SZ9kqNzGfK6NGTOGt956i0MPPXSrvG9CiC1H5jgJIbaKXC7Hww8/zOc+9zmOO+64Pl/nnnsu3d3dPPLII4C/MOlbb73Vp3oWrL2Cu2ZNonUlSGPGjOHll1+mUCj0tP3973/vUyZ5zVXij14VfuWVV3jppZc2+7VWVFQwbdo0HnjgAe677z7C4TDHHHNMr9u0tbX12k4kEowdO3arlxs+9thjMQyDq666qs+VcKVUT1xTpkyhtraWGTNm9Pod3nXXXf3O/amtreXAAw/kjjvuYPHixX2eY431vX/bIkbwE66Px7cmnpdeeonKysqe4VLrizWZTFJTU8Nzzz3Xq/3Xv/51r23DMJg2bRp//etfez3nrFmzePLJJzfr9W+KDf2tbK6tEecaRxxxBAA33nhjr/Y1vTBHHnnkZj/2xlrXZ0NXVxd33nnnZj/mxnyuHX/88Sxbtozbb7+9z21yuRyZTGazn18IsWVJj5MQYqt45JFH6O7u5uijj17n/r333pva2lruvfdeTjjhBL73ve/x4IMP8qUvfYnTTz+dPfbYg/b2dh555BFmzJjBLrvswpgxY6ioqGDGjBmUlZURj8fZa6+9GDVqFGeccQYPPvggn/3sZzn++OP54IMPuOeeexgzZkyv5/3c5z7Hww8/zBe+8AWOPPJIFi5cyIwZM5g4cSLpdHqzX+8JJ5zAV77yFX79618zbdq0XmWZwZ9I/qlPfYo99tiDqqoqXn/9dR588EHOPffczX7OjTFmzBiuvvpqLrnkEhYtWsQxxxxDWVkZCxcu5C9/+QtnnnkmF110EaFQiKuvvpqzzjqLQw45hBNOOIGFCxdy5513btT8oV/96lfsv//+7L777px55pmMGjWKRYsW8dhjjzFz5kwA9thjDwAuvfRSTjzxREKhEEcdddQ2i/Gtt97i5JNP5vDDD+eAAw6gqqqKZcuWcffdd7N8+XJuvPHGnpPn9cUaj8c544wzuO666zjjjDOYMmUKzz33HHPnzu3zfFdddRVPPPEEBxxwAN/61rdwHIebbrqJnXbaqdd8pI19/ZtiQ38rm2trxLnGLrvswimnnMJtt91GZ2cnBx10EK+++ip33303xxxzTE9xma3pM5/5DOFwmKOOOoqzzjqLdDrN7bffTl1dHStWrNisx9yYz7WvfvWrPPDAA5x99tk888wz7Lfffriuy+zZs3nggQd61qsSQpSAbVa/TwixXTnqqKNUJBJRmUxmvbc59dRTVSgUUq2trUoppdra2tS5556rhg0bpsLhsBo+fLg65ZRTevYrpdTf/vY3NXHiRGWaZp9yy7/4xS/UsGHDlGVZar/99lOvv/56n3Lknuepa6+9Vo0cOVJZlqV222039fe//12dcsopfUoTsxHlyNdIpVIqGo0qQN1zzz199l999dVq6tSpqqKiQkWjUbXjjjuqa665plfZ5HVZU2L5z3/+8wZvt6YceUtLyzr3P/TQQ2r//fdX8XhcxeNxteOOO6pzzjlHzZkzp9ftfv3rX6tRo0Ypy7LUlClT1HPPPdfnd7i+ktzvvvuu+sIXvqAqKipUJBJR48ePV5dddlmv2/z4xz9Ww4YNU7qu9yn3vSVjXJfm5mZ13XXXqYMOOkg1NDQo0zRVZWWlOuSQQ9SDDz7Y5/brizWbzaqvf/3rqry8XJWVlanjjz9erVq1ap3Hy3/+8x+1xx57qHA4rEaPHq1mzJjR81593Ma8/oMOOkjttNNOfe67ruN3Q38rH7emHPma8vYb8kniXBPrx8uRK6VUsVhUV111lRo1apQKhUKqsbFRXXLJJSqfz/e63ciRI9dZ2n99fyvre23r+pt55JFH1OTJk1UkElFNTU3qJz/5ibrjjjv6HKvri2Fdx+HGfK4VCgX1k5/8RO20007KsixVWVmp9thjD3XVVVeprq6uvr9EIUQgNKW2wGxSIYQQQgghhBjEZI6TEEIIIYQQQvRDEichhBBCCCGE6IckTkIIIYQQQgjRD0mchBBCCCGEEKIfkjgJIYQQQgghRD8kcRJCCCGEEEKIfmx3C+B6nsfy5cspKytD07SgwxFCCCGEEEIERClFd3c3Q4cORdc33Ke03SVOy5cvp7GxMegwhBBCCCGEECViyZIlDB8+fIO32e4Sp7KyMsD/5SSTyYCjEUIIIYQQQgQllUrR2NjYkyNsyHaXOK0ZnpdMJiVxEkIIIYQQQmzUFB4pDiGEEEIIIYQQ/ZDESQghhBBCCCH6IYmTEEIIIYQQQvRDEichhBBCCCGE6IckTkIIIYQQQgjRD0mchBBCCCGEEKIfkjgJIYQQQgghRD8kcRJCCCGEEEKIfkjiJIQQQgghhBD9kMRJCCGEEEIIIfohiZMQQgghhBBC9EMSJyGEEEIIIYTohyROQgghhBBCCNEPSZyEEEIIIYQQoh+BJk7PPfccRx11FEOHDkXTNP7617/2e59nn32W3XffHcuyGDt2LHfddddWj3NrWdGR5d/vreChN5by7/dXsKIjG3RIQgghhBBCbDVvL27nwdcWc8fzH/DgG4t5e3F70CFtNDPIJ89kMuyyyy6cfvrpHHvssf3efuHChRx55JGcffbZ3HvvvTz11FOcccYZNDQ0MG3atG0Q8Zbz2sI27nn5Q5Z15nvahlVE+MreI9lzVHWAkQkhhBBCCLHl/XtWM79+Zj5vLu7sadt9RAXfOngsh02oDy6wjRRo4nT44Ydz+OGHb/TtZ8yYwahRo/jFL34BwIQJE3j++ee54YYbBlTitKIj2ydpAljWmeeelz9keEWUhspYQNEJIYQQopS1pPLMWZkiZbskIwbj65PUJiNBhyXEBr29uJ0Zz8ynuSvHpEqTvGFhGNDclWPGM/Opi4eYPKIq6DA3KNDEaVO99NJLHHbYYb3apk2bxne/+9313se2bWzb7tlOpVJbK7yN9t7yrj5J0xrLOvO8t7xLEichhBBC9PH20g4efmMZLelCT1ttIsyxewxj8vDKACMTYsPmNqdRnR189++/Y5/Zr3Diub+haEUxDY207TC3OV3yidOAKg6xcuVK6ut7d+PV19eTSqXI5XLrvM/06dMpLy/v+WpsbNwWoW5QV979RPuFEEIIsf1pSeX565vL8BTUJSyq4mHqyiw8BX99cxktqXVflBWiFBS7u/nNT07lSy/9leEdK9h95n9p7rZpSxcouB55p/TPfwdU4rQ5LrnkErq6unq+lixZEnRIlEeMT7RfCCGEENufOStTaJrO0o4s7yzvYtaKFO8s62JpRxZN05mzMvhRNUKsj1Vext93PID5VcP58glX88jEgwDIOx7LO/PEwqV//jughuoNGTKE5ubmXm3Nzc0kk0mi0eg672NZFpZlbYvwNtpOQ8sZVhFZ53C9YRURdhpaHkBUQgghhChlOcdjSXuaoeURRlbrFBwPK6RTKPrtOae0hzmJ7Ux7O/zwh/DNb8LOOxMxDO76/JnMHvUDJiZjjCl6REI6Hdkiby3uJGJI4rRF7bPPPjz++OO92v71r3+xzz77BBTR5mmojPGVvUfy8BtLWdVdwEVhaBp1iTDH7Tlc5jcJIYQQog9DKUbXlvFhe5p03sXxFCFDI24ZjK4tw1Aq6BCFANeFO+6ASy6BtjZ4/3145hncosNJh07kb28tZ9GCFSgUmqbRVBPntP1H4RadoCPvV6CJUzqdZv78+T3bCxcuZObMmVRVVTFixAguueQSli1bxu9//3sAzj77bG6++Wa+//3vc/rpp/P000/zwAMP8NhjjwX1EjZbU02cvUdXsbAtS6bgEA+bjKqOMaIqHnRoQgghhChBlbEwbRmbd5am6MgWUAo0zW9PWCEqY+GgQxTbu1dfhXPOgddf97cnTYKrrgJNY0h1hN8+/yEZu0hNWRhXgaFBxi7y7Jxmzth/ZLCxb4RAE6fXX3+dgw8+uGf7ggsuAOCUU07hrrvuYsWKFSxevLhn/6hRo3jsscc4//zz+eUvf8nw4cP57W9/O6BKkQPkCy5/m7mMR99azqrU2op/dUmLlkyBr+zVRGQAjPMUQgghxLbTni/wztIuUnkHTdPQNIWGRirv8M6yFO2TCv0/iBBbQ0uL38P0u9/528kk/OhH8K1vQSgEwKqUw4quPItas3TbawtBlFkG2ur9pS7QxOlTn/oUagPdynfdddc67/O///1vK0a19c1e2dUnaQJYlbJ59K3lTBlZya4lXo5RCCGEENtWW3eRjmyBZMTE1DU8BboGjqfoyNi0dReDDlFsr+6/f23SdMopcN11MGRIr5t05YosasvhuIqEZaCUP1TPcRWL2nJ05Ur/+B1Qc5wGiw9a0n2SpjVWpWw+aElL4iSEEEKI3jRFMhqiOWWTsddenY9bJvVJCzSZ4yS2oXQaEgn/57PPhpde8nuY9ttvnTfXDR3X8yi6HrmPdC6ZGui6v7/UlX6Eg1CxnzL1/e0XQgghxPanOm7hKUXecTENDUPXMA2NvOPiKUV1vLSqCItBqrnZ71XafXewV3cEmCbce+96kybwh+TVlVk4H8vvHQV1ZRZlVulPU5HEKQDV8RAVsdA691XEQlTH171PCCHEltGVKTBzcQcvzG9l5uIOujIyN0SUPg3YeWgFVbEwBUdRdBUFR1EVC7Pz0Aq0oAMUg5vjwC9/CePGwe9/D/Pnw7//vdF315Ri/x1qGVnVewmhkVVR9t+hFm0AVIWUoXoB2HFIGVNHVfH6og46c0W/HCMaFdEQU5oq2XFIWdAhCiHEoDV/VTdPz1pFKr92rEgyYnLIhDrG1snnryhd6YJD2IRdhiVxhoLjKkxDw9TAMv39QmwV//kPnHsuvPuuvz1lCtxyC0ydutEPYaDhuQ6H7FhL2DCw16xD5rgUig7GAEj9JXEKQGN1gsMm1JGzXdqyRVzPw9B1qmMhPj2hnsbqRNAhCiHEoNSVKfRJmgBSeYenZ62iNm5RHpeSzqI0WaZOW9qmIm4RC5kUXI+woZMtOrSmbSxTBhKJLSyfh69/Hf74R3+7uhqmT4fTT4dNXLBWNzRG1yV5dk4LK7vyPcVNhpRH+NT4WnRDEiexDvmCi+fByXs2MLfVpitboDIWZmyNRZetyBdcKUcuSl6+4NKStv0rRqZObcKS41aUvIVtmT5J0xqpvMPCtgy7SuIkSlRZxKAuGeU/c1tZ1Z3vaa8ri3DQuBrKIvIZLLYwy4KODn/BsLPOgquv9pOnzRCPGoxtb2aPQ8f0Pf9d/AGh6JgtHPyWJ4lTAFamcjhFh3vfXkVrpoDjKcKGTlUsxGcn1LEylaOpRnqdROlq6c4ztzlFV86h6HiETZ1k1GRcfZLaskjQ4QmxXpnChqvv9LdfiCB1Z11a0zamDsloiDUr4Jo6tKYLdGfl+BVbwFNPwS67QE2NnzDddBN0dsIee3yihy122HhVI3lxURd20SNf9MgWXFal80yoGUmxY90Vp0uJJE4B6OzO8PS8Np6b10pz99oJyfVlYcKmQXXCBEmcRInKF1zeW9bF7JXddOaKuK6HaeiUR0MUHcXeo0PS8yRKVryfY7O//UIEqdt2mL2im3jEpDph4XoKQ9fIFV1mr0jRPbE+6BDFQLZkCVx4Ifz5z/CNb8Btt/ntY7ZMT1B5jcXM5RkeeWsFs1eme9p3HJIgtmcjuw6Nb5Hn2ZokcQrA8m6Xf89q7pU0ATR3F/j3rGb2G1vDrsGEJkS/VqZyvL+imznN3aRyRTyl0DWNZDSEp6CpJi49pqJkjaqOk4yY6xyul4yYjKou/X/cYvtl6BqmrrGq26bgeD0LiIZNnfJICEMv/TkiogTZNlx/vT8ML5v1F1WKxXp6NLeUzjzc99qSXkkTwOyVae57bQlN03bcYs+1tUjiFIDWtN0naVqjubtAa7r0uyrF9mtVyub95V2s6rbxPlI5NGM7uK7HlJGVkjiJklUeD3PIhDr+9V4zK1L5niv2DckIh02sk8IQoqTVlllYIQPL8UiETRR+ifKi61cnqy2TdZzEJnriCTjvPJg3z9/ef3+4+WZ/qN4WtiKV65M0rTF7ZZoVqdwWf84tTRKnAPR3QUguGIlSlsoV+yRNAJ6CVd02qVwxmMCE2Ejl0RC7j0yyoitCJu8Qj5g0lIcpi8gaeqK0GYbOZyfV886yFHbRw1UKQ9exTI2dh5VjGFJVT2yC3/wGzj7b/3nIEPj5z+Hkk7doL9NH5YreJ9pfCuQvLAC1iQiNleueQN9YGaE2IZPrRenSdW29w0EMXUOXzF+UsDVz9P63OMXsld0sasswZ2U3/1uc4r1lXeSlOIQoYdGQwfCKGFWxEAqF6ymU8qiKhWisiBINyRw9sQm+9CU/YbrgApgzB7785a2WNAFUx8PEw+tOPeJhneoB0OMviVMA6hM6h09q6JM8NVZGOGJSA/UJeVtE6UpGQ4yoihP62HoLIUNjRFXcr/QkRIlaM0dvbnOaJe05lnfZLG7PMbc5zfsrulk5AIaKiO1XfZnFK4va6cg5xC2ThGUSt0J05BxeXtROvQzVExvy6KN+0Qe1eshIVRXMnw+/+AUkk1v96UdWhNh7dHWf5Cke1tl7dDUjK0r//EGG6gVkrxHl5IsOqbxL0fEImTrJiMFeI8uDDk2IDapJhNlpaBmxkEZHrojjKkKGTkXUZFRdgppE6V8xEtuvVSmb+avS2E7vISG24zF/VZpVKVvm6ImStbwrT8HxWNqRoztfRKHQ0CiLhIiHDZZ35WmojAUdpig18+fDd78Ljz3mbx95JBxzjP9zfNsVxEl3FTlpj2GgFAvasnieQtc1RlfH+PKUYaS7Sn+ovyROAehMu5iuy2cn1rO0y18ArDwWZni5RTFr05mWoU6idA1JRmmsjK1efFHHUQpT04hHdBorYgxJRoMOUYj16raLFBwPXfMn1Huri0OYhk7B8ei2S/8ft9h+tWYKrOq2iYcN4mHDn+O0emjVqm6b1sy6C0+J7VQ2C9deCz/7GRQKEAr5w/IOOyyQcGxD5/1VbZywZyMt6QLdtkOZZVKbCPNucxs71W3ewrrbkiROASigeG5BB+8sS5GyHZSn0HSNpGWy87AkB+5QE3SIQmxQpugSCRnYjkKt7jGNhAyyjswPEaUtHjbRNL+6adFdW+EkZGjUJCziYfm3KEqY5yf93fkimYLb0+MUDxt+RT2v9CfXi21AKfjLX+D882HxYr/t05/2F7IdPz6wsAqu4tG32viT3UzENHrK6ecdl4RlssMhVYHFtrHkP0QAip7i6dmtLE/l++xr6S6wz5jSz7jF9qslbWMXXeyiwnY8XA88x8MqKvIFl5a0TWOVDBURpakmbmGZOu7HykK6niIS0qmJyxwRUbpiEQPXg7ZMEe8jSVK+6FEVt4hFpDiEABwHfvADP2kaMQJuuAG+8IWtWvhhY3QXXOyiS13CL6vvegrT0MkXHDqyBboHQHEeSZwC0JVzWJXumzQBrErn6cr1XZhRiFKRzhdZ2pHz18cLG7iuh2no6Dos7cgxsUGGOonSZa4u26zhD3tas4BzTTzMzsPKMU0ZKi1Kl+vC8MoobWmblal8zzpOQxIhGiujuKV/3im2lnQaLMsfjhcK+Wsx/ec/cMkl/mK2JUBHMaYuwTtLU72GldbEw+w8PImO2sC9S4MkTgHwlF9SVNO0njWbNMBVoJTqsz6OEKXEdjyKrmJ5Z67XBHvL1BlaEe0z6V6IUuJ4MHz15PlswaXoeYR0nVjYYFhFDDl8RSlzlWJZR5a6pEVTTRxn9YWrbMFhaUcWV8kJxHZHKXjgAbjwQn9o3oUX+u2HHRbYXKb1iVkmS9tzdH1svceuXJGl7TliVumnJaUf4SBUFQtxyA4xvjR1PMtXF4eoiIVpKLf486tzqIqVfjlGsf2KhAy6coV1ViXryhWIyDoiooRZpl8Gd0R1jFxxbVXTaMjA89buF6IUhQ2dmGVgFz3StoPjeZi6jqFBzDIIywK425f33oNvfxueecbf/sMf/ORJL83jwFOKMgu+sNtQlALbcbFCBhowv7kTbwAk/pI4BaC2zOTYXcbw0cRaAywTjt1lDLG4vC2idOWLLo2VMQpOhrS9dlhpwjIZURknX5SxIqJ01SYsFpppCo4ibBiEDT/Rdz0Imxq1CZnjJEqXoUN9MsoHq7rJFF1cDwzdJR4yGFkdR/Km7UQqBVddBb/6lT+fKRLx5zR973slmzQBFHNFvrPHcFR5gmWpPN22Q3nEpKEsgjY8QXuu9If6yxl6AEIa5IFb/7WA2StTKOXP19txSJLT9h1BuQyxFyXMMnXyjsuomhhK0TPUSdMg5zhyxV6UtEjYYEJDklkrUhSctVc3w6bGxKFJImHpMRWlyzR0EpZJrujRmSni4c/R02MaCcvElMxp8Pv3v+GrX4WVK/3tY47xiz80NQUZ1UaprYrSmXf47VPzeHt5qqd98tAkZxw4itpI6aclpR/hIHX3y4uZtdI/aNZM7py1MsXdLy/m+4eNDjQ2ITYkEQkxrCLK0o5cTznnAi4hQ6OxKkoiIkNNRWmrLYtQZoX8CpGOh2Xq1CYsSZpEyUvni7RnbIYkLRrKIziewtQ1lFK0ZWzS+dK/Yi8+oaFDobUVdtjB73H67GeDjmijRcIav/v3ImYuS/Vqn7ksxe+eX8SlR+wQUGQbTxKnACxos5mzMk2+6PZZR2TOyjQL2mx2HRVggEJsQG3CorbMIhkJ0Z4tkC+4RMIGVbEwVkiXoU5iQIiEDSmbLwacbMHlw/YszV15ip4CD9AhpGvUl0fIDoByzmITdXb6vUzHHedvT5wITz4J++3nV9EbQBa02vxvSdc69/1vSRcLWm2mlPj5ryROAUjZDlnbwXVVT1U9ANdVZG2HlC3lyEXpioQNhlZEeXrWKlL5tcdqV7bIoRPq5Kq9GBDWrDkmPU5iIHE9WNyWpTNXXL3WrT9mRdfpWVdPDBKeB3ffDf/3f9DWBm+8Abvu6u875JBAQ9tcaXvDPaL97S8FkjgFIBY2cTy1uvz42nYN0DxFTFauFyUsX3BZ3pljeGWMVL5I0fUIGTrJSIhlnTmGVcTkBFSUtJbuPG8v6aIlbfccv7UJi8mN5dSWRYIOT4j10jUImzo6GpquUGj+uQOa3y5zpAeHN96Ac8+Fl1/2t3fcEWw72Ji2gKQVQsfvKP04ffX+UiezCANQWxZmh7p4n2W+FLBDXZzasnAQYQmxUVrStl+RzNSpSVg0lEepSViETZ2Co2hJD/wPdzF45Qsuryxs593lXSztyNGcslnakePd5V28srCdvAx1EiVM02BcfRmVsXDPOYQCKmNhxtUn0SRxGtja2+Gb34Q99/STpkQCfvYzeOst2GuvoKP7xEbWWOw+sqJP8qEDu4+sYGRN6Q89lK6NANg5h8/vOgxv5jJmr0z3tO84JMExuw3DzslQPVG6+lvgVhbAFaVseWeOD1ale80vBSi6ig9WpZk4JMnoukRA0QmxYRXRMJ6nGF4VZVRtHFd5GJpO0fXwPI+KqFx4HbBc10+O5s/3t08+2U+ahg4NNq4tKJv2OG3fJpRaxDvLu3qqo+08tJyv799ENl365w+SOAUg73m8vrCVQ8bVMm1iPfmiSyRkUHQ8XlvQSt3kwfNHIgaf/sqNSzlyUcr84XnrXmSx6Po9ppI4iVJVFQ+z45Ay3lveRcp28TwPXVckLZ0dh5RRFZfEacAyDPjud2HGDLj5ZjjooKAj2uK6ii5vL2/mnE+NoTltk84VKYuGqEtYvLhgGZOH1gcdYr8kcQqA64Fpmry3PIWrwFGrV/4GYpYpkztFSfvoAqIfJwuIilKn9zMJpL/9QgSpLBpmQkMSBXRk184xrYyF2GlokjLpcRo4Wlrgkkv8dZg+9zm/7eyz4ayzwBycp+eu61J0Q9z/xhLsoofjKkxDwwrpNCQtXLf0h0oPznemxCUjIariIbrtIkXPL5yilAIDquIhkrIOjihhsoCoGMhqE2FiYWOdZZtjYYPahJx4itJVm7CoiIfZa1Q1LWmbjO0Qt0xqExaGIReuBgTX9XuVfvhDv9T4s8/6azGZpt/rNIglrDCd2SJL23PkHQ9P+Qs4R0ydiKmTsEr/81cSpwBEQjpp22F5Z5580UMphaZpREI61fEwkZAMdRKlTRYQFQPVkGSUiQ1lvL+iu1fyFAsbTBxaxpBkNMDohNiwdS0H0ZYp0inLQQwML7zgV8ubOdPf3nVXuOWWQdvD9HFKUyzuyLGq28ZxvTVTnDANnXBIR2nrHkZdSraPd6rErEzlCRk69WUR8o6L6ykMXSNiGoQMg5WpfNAhCtEvWUBUDESRsMFOw8oJmRpdOYei4xEydcqjJuOHSI+pKG1rloOoT0ZAy2MXPayQfz4hy0GUsOZm+P734fe/97crKuCaa/xheYO8l+mjOrIFMnmHdN4h95FCUlFTJ5N36MgWAoxu40jiFAAPxZsfdjCyJk55LNQzRtl2XN78sJ09myqCDlEIIQYt6TEVA1VL2qal2y+hv6bIie145AoZHC9KS9qWC1ql6PXX1yZNX/86TJ8OtbXBxhQAD40FrRmGlkcwDWN1cRMdx3VZ0JrBo/TnmEriFIBEOASaznNzW/locSdDg5HVcX+/EEKIrUZ6TMVAlM4XeyVNaxRdxdKOHBMbigFFJvpYtQrq6vyfjzwS/u//4NhjYerUYOMKUCKsM7YuwZL2LEVPgfLXJjN1jbF1CRLh0p+qIolTADylGFsbpa4sjKFpOEph6hqup0hGDTxV+mM8hRBCCLFt2Y63wXL6so5eCVi+HC66CP7xD5gzZ23ydN11wcZVAiKGyeTh5eRsl5aMjVKga1ATt5g8vJyIUfppSelHOAgpVzFpWAWvL+qgudvGUwpD06grs9h5aAVqPR+KQgghhNh+xcLmBqtCxsJyWheYQgF++Uv40Y8gnfa7Uv75T/jKV4KOrGSYhoZSiuFVERoqo3ieQtc1DE2hlF+avNSVfp/YIBSzDBa2ZsgUHBIRg7hlEo8YZAoOC1ozxCwZZy+EEEKI3qJhg3H1ZcQ+Nh8vtro9KvP0gvHvf8Muu/gFINJp2Htvf16TJE29NHfnyRVciq6i6LoUPc//7ipyBZfm7tIvjiaXJgJQVPD20i46c0VAQ6HQV3/vzBb5zMQhQYcohBBCiBKzZgHyXRrLaOkuksk7xCMmtWUhXE/WcdrmPA++/GW47z5/u7YWfvpT+NrXQJe+iY/TDZ3XFnYyvDJCImLieP5UlXTe4bWFnRw4ri7oEPsliVMAurIFFBrxsAkaeMovDOFPbdLoGgDlGIUQQgixbUXCBhWxEE+910wq7/bMkU5aBoftVC+VIbc1XfeTJV3312e66iq/1LhYp7KQQTJmsqAtQ8jQV89x0ii4LjUJi7JQ6R+/kjgFQDc0TB3aM0VyxbXjlKMhg7oyC30AjPEUQgghxLbVlSnw9pIulnflac0U8JRC1zRq4mHeWtLFiMo45fFw0GEObk88ASNHwoQJ/vaPfuSXGN9ll2DjGgAMU+OAsdXMae4mX/BwlV9RzwppjK8vwzBL//xX+hEDUBO3UAo6cw62o3q+OnMOSvn7hRBCCCE+amFbmneWpcgWPWJhk4QVIhY2yRY93lmWYmFbOugQB6+FC+GYY+Dww+Gcc9YME/J7mCRp2ighpREydFwPbM/Ddj3yrovrQcjQCSlJnMQ6ZG2HyY3lNFZEMHV6vhorIkxuLCdrO0GHKIQQQogS05opkl7POULadmjNyDpOW1wu5w/BmzgR/vY3ME3YfXcoyu96U7k6zG3uxnUVlmlgmTpR08B1ld8+ALISGaoXgI5skVSuyPghCXZsSOK4anWJRo9UzqEjK3+MQgghhOhNY8PLlfS3X2wCpeDRR+G73/V7mwAOPhhuvtlPosQm68oWya6unpd3PNTqBXAjpo6uR+gaAOe/kjgFIBkL8d6yFPGIQcIK9Rw4abtIJu/yuckNQYcohBBCiBLTWBEjFtLpth1sx+uZ42SZOmWWSWNFLOgQB4+HHoIvfcn/edgwuP56f1sr/eFkpcpTipUpmxVdNkVvbZIf0jU0TcNTpZ/4S+IUgKRlMrwqxqyV3ShlAwrwD5oJQ8pIWvK2CCGEEKK3EdVxdh1RznNz28gX3Z7EKWzo7DqighHV8aBDHDw+/3nYdVeYNg1++ENIJIKOaMAzDI2WtE3I1IgZRk/HQdH1aEnbGAOgOJqcoQegrTvPgTtUo5RicXsWd3U58hFVMQ4aV03bAFgATAghhBDb3tDyGCOqsrSk9Z6h/rUJi2Hl0aBDG7iUgr/8BWbMgL//HcJhCIXgtdf8OU1iy1CwQ22CJZ053NU9ThoQCRl+b2npdzhJ4hQEw9B5e1kn4+oS7DysgoLrETZ07KLDW0s7OXyiDNUTQgghRG8rUzlmN3dTnbCoilsUPY+QrqNpMKu5m6baOE010jOySebMgW9/G/71L397xgw47zz/Z0matqiQrjNpeDmu59GaKfT0ONXEw0waniQ0ABYNliMiAGWRMMva88RDIcKmjvIUGIpswWVZe56yiKzBIIQQQojeWtIFMrbbq62A22t/U822jmqASqfh6qv9uUvFIlgWfP/7cMYZQUc2aA2pCLHyrSzJaIj6ZBTH83tMcwWHlZ1ZhuxSH3SI/ZLEKQDduQLH7j6cB99cyqyVa9dcmDAkwXG7D6c7VwgwOiGEEEKUIs9TaBrEw/78kI/2OGUKLp43AMY6BU0peOABuPBCWLbMbzvySPjlL2HMmGBjG+SWttrsPrKKf73fzNzmDAqFhsbwygj7j61haavNnqODjnLDJHEKQDwS4q6XP6Q1XaAhaeEp0DVoTRd45K3lnPOpsUGHKIQQQogSU5uwqIyFmLMy3Ws9p4RlMn5IgtqEFWB0A8jvfucnTaNH+wnT5z4XdETbBQfFw28sY+KwJBMaktiOh2XqpG2Hh95YxtkHlXjWhCROgUgXisxu7kYDDH1tBRHXU8zOF0kXSr+OvRBCCCG2rep4mJTtkCv2XgQ3V3Toth2q4zLUf51SKb+nqbzcn1Rz001w//3+0LxIJOjothumqdOSKfDP95tRijVFpdE0sEwD05Q5TmIdcgWXmkSYfFFhaPg9Tjq4HkRCGrmC2/+DCCGEEGK7krIdGiuiuI6iK1/E9RSGrlEeCdFYGSVlO5RL8rSWUnDvvfC978Exx8Ctt/rt48fD5ZcHGtr2KGzA6JooyWiYZDSE4yrChkZnrkgqVyBsBB1h/yRxCkDMNBhWEWVll0226KJQeEojHjYYUm4RMwfAkSO2e/mCS0va7ulqr01YRAbCp54QQgxQtuNRHg0ztk6nuTuPXfSwQjr1ZRHilonteEGHWDreegvOPReef97ffuYZyOUgKmXbg+IUFEfuPJTH3l7Bmx92+B1OGoytSfC5XYbiFEp/jp4kTgFoqrEoswyaNUiEDTxAx++xLLMMmmpkjLIobS3deWatSFFw1n7ILTTTTGhIUlsmwx6EEGJrsEydrlyBpR05iq7/+Ws7HrlChuGVUSyzLOAIS0BnJ1x2Gfz61+B5EIv5C9hecIFfOU8Eprbc4s8zl+EBOw0tX11VTydXcHh2TgvfkjlOYl3a0x67NFaypCPP/FWZnvaxdXF2baykPS1XjETpyhfcPkkTQMFRzFqRoswKSc+TEEJsBUnLpC1dIFdwyRbdnqF6sZBBW7pA0trOT+teeAG+8AVoafG3jz8efv5zaGwMNi4BQFumiK6D7bik8g5Kga5rhA3QdZO2TOnP8d/O/8KC0ZYv8Lc3l7PvmCoOm1hPvugRCel0Zwr89c3l1B8sV+xF6WpJ232SpjUKjqIlbdNYFdvGUQkhxOCXsh2GJi3iYZ1swSNbcIhZJrGQTkUkJHOcdtwRXBcmTPALQBx6aNARiY9I2w6pnENVPEzY1HFdMA3NT6RyTq9KkaVKEqcAeJ6iPB7iydmr6MoVe1ZOLo+GGF4RlXUYREnrbwy9jLEXQoitI50v4qL45/vNLGzN9ixnMqomxrG7DyOdL/0r9ltUWxv88Y/+XCZNg+pqePppP3EKb8cJZImKhgyqExYLW9OkbdfvcdI04pbOqJoE0VDpj1Yp/bp/g1DCMunKF+nMFfloitSZK9KVL5LY3rvaRUmz+ikX2t9+IYQQm8d2XO5/fSkftmcxDR1TB9PQ+bA9y/2vL8V2tpOqvK4Lt90G48bBeefB3/62dt8uu0jSVKISEZOM7dKZc7Adb/WXv52xXRKR0j//Lf0IByFPKarjYVpSBVIf6ZZMWibV8TCekh4nUbpqExYLzfQ6h+uFTU0WYBRCiK1kaXuOlm6b9kyRbGHt+UMsbBIydJa259h1RIABbguvvOL3ML3+ur+9885QVxdsTGKjpPNFImEdA2jP+cevBtTEQ0TC+oDoMZXEKQBKaSigrsyiuiyM8hSarmGg9ewXolRFwgYTGpJ9CkSETY2JQ5NSGEIIIbaSlF2kPVMkX+zds5QvurRniqTs0j/x3GwtLXDJJfC73/nbyST8+MfwrW+BKaezA0HB9Zi1LEXMMplQFsFTHrqmky04zFqW4oid6oMOsV9ypAXAcz1QCk0HXYHSNbTVKycrpfz9QpSw2rIIZVZI1nESQohtKGLqZGwHQ9cw8S/CavjLmWRsh8hgHip91FF+bxPAKafAT34C9aV/oi3WMnQdV8GKrjzOR+bzm7pGMhLC0Ev/+JXEKQCe5h88YVPH0HQ/49Z1XM/D0HU86XASA0AkbEj1PCGE2IYqohbj6hPMbU7jfWSWtIbGuPoEFdFBNlR6TfUsgCuv9HucbrkF9t030LDE5gkbOrVlYRzPw/EUSik0TcPUNWrLwoSN0k+cSj/CQSgWMqgrs9CBzmyBjmyRzkwBHX/4XmwAVBURQgghxLZlGBqfm9zA+PoEpq71fI2vT3DULg0YxiC58rpypd+r9KtfrW377GfhjTckaRrIlGLS0CRDyyMkoyGSkRDJaIih5REmDU36iXKJkx6nAERDBqauYegalfFwTzlRDYVpaAOiHKMQQgghtq2JDUmembOSg3es5bAJ9eSKLtGQgas8lndmOWbX4UGH+Mk4Dtx8M1xxBaRS8Mgj8PWvQyLh7x8AQ7nE+oUMjWTUZFRNHFeB43mYuo6hQTJmEhoAib8kTgHozBWoiJlMbEji4a97EzF1NCAS0ujMFYIOUQghhBAlpjYZ4djdG3nojaUsac/heApT12isivKlKSOoTUaCDnHz/ec/frW8d9/1t6dM8YflrUmaxIAXDYcImwbViTBoGkXHwzINPOVhGQbRcCjoEPsliVMADHRcV1F0PVwFrutRREPTFCFdx5ARlEIIIYRYh4byKIdNqGNFl03GdohbJg3lFvUDNWlasQIuvBD+9Cd/u7oapk+H008HQ0bgDCbpfJFISOfNxd20pgs9I65qEmH2HVMt5cjFuiWiBgUPFrRmydoOLgpD04iFTcbVJ0hE5YNCCCGEEL3lC+7qpSCgKm5RFfeLQdgOzFqRoswKDbzqpm1t8MADfhGIs8+Gq6+GqqqgoxJbgWHo/PO9ZpZ35dE1DYVCQ6M9UyCddxh/cDLoEPsliVMAHAeWd+ZZ0ZUjX/T8qiK6RsQskrBMHKf/xxBCCCHE9qUlba9z8XGAgqNoSdsDo9rpvHmwww7+z5Mm+UUg9t4bdt892LjEVpWyHRa1ZYlbJrGwiVKg6xoZu8iitiwpu/RPgCVxCkCXXWR5Vw5d00hGQz0HTtFxWd6Vo2swL2AnhBBCiM1iOxte57G//YFbvBguuAD++lf43/9g55399m99K9CwxLZRdFxGVMVY2pFnVXe2p73MMhlRFafouBu4d2mQxCkAjud/sKVth4ztwuol7OKWQTRs9OwXQgghhFjD6meB2/72B8a24Re/gGuugWzWr4733/+uTZzEdiERMckWXAquy0fr5xVcl2zBIREp/bSk9CMchCJhg1SuSGfuo12Sis6cg2XqA298shBCCCG2utqExUIzvc7hemFTozZRggvg/uMfcN55MH++v33AAX7J8cmTg41LbHNRwyQZCdGVKxIJ8ZHleCAZCRE1Sj8tKdFLE4ObgUZDMkJF1CRsaoQNDcvUqIiaNJRHMSj9OvZCCCGE2LYiYYMJDUnCZu/zhLCpMXFosvQuvJ5yChxxhJ80DRkC99zjlx2XpGm7lMrZ7NlUSUN5BA0wVidNDeUR9myqJJWzgw6xX4EnTrfccgtNTU1EIhH22msvXn311Q3e/sYbb2T8+PFEo1EaGxs5//zzyefz2yjaLUSHxuoYDeUR6hIRasrC1CYiNJRHaKyKlsC7IoQQQohSVFsWYWpTNeOHlNFUE2f8kDKmNlVTkyjBcuS77w6m6ZcbnzMHvvxlv3qe2C6VxcLMWtHFxIYkh08awiE71nH4pCFMbEgya0UXZbFw0CH2K9A+sfvvv58LLriAGTNmsNdee3HjjTcybdo05syZQ11dXZ/b//GPf+Tiiy/mjjvuYN9992Xu3LmceuqpaJrG9ddfH8Ar2Dxh3V/HKRY2iFkGrgeGDihwXUVYVsYWQgghxHpEwkbpVc9TCh591F+w9pBD/LZzzoHPfhbGjw82NlESorrGqNoEby3pIu+4PUP1IqbBLo3lRPXST6oDTZyuv/56vvGNb3DaaacBMGPGDB577DHuuOMOLr744j63f/HFF9lvv/04+eSTAWhqauKkk07ilVde2aZxf1JF16M9UyAWNnA8cDUPQ9cxdejIFCi6UhxCCCGEEAPE/Pn+PKZ//APGjoV33wXL8nubJGkSq6UKLqNr4hSKHq3ZAo6rMA2NmliYMbVxUoXSr6oXWNdGoVDgjTfe4LDDDlsbjK5z2GGH8dJLL63zPvvuuy9vvPFGz3C+BQsW8Pjjj3PEEUes93ls2yaVSvX6ClpXrkjcMlEfm8uk0IhZJl05KUcuhBBCiHXryhSYubiDF+a3MnNxB12ZQjCBZLPwwx/CTjv5SVMoBMcdB1IdWKyDAl5b2Ep5LMSkoeXsOKSMSUPLKY+FeG1BK+teoay0BNbj1Nraiuu61NfX92qvr69n9uzZ67zPySefTGtrK/vvvz9KKRzH4eyzz+YHP/jBep9n+vTpXHXVVVs09k8qahpYpk6mUMR2FEqBprlYpkbSMomaJTa5UwghhBAlYf6qbp6etYpUfm1l3mTE5JAJdYytK9s2QSgFDz/sr8m0eLHf9pnP+AvZSg+TWA9D04iEwrzxYQe2o/CUQtf8Amkjq+IYA2D+24CaTPPss89y7bXX8utf/5o333yThx9+mMcee4wf//jH673PJZdcQldXV8/XkiVLtmHE6zasymJV2qYrWyQaNrBCOrGwQVe2yKq0zbCqEiwnKoQQQohAdWUKfZImgFTe4elZq7Zdz9MLL/g9S4sXw8iRfhL1xBOSNIl+RS2dSEjHMnWs1R0JkZBO1BoYnQaB9TjV1NRgGAbNzc292pubmxkyZMg673PZZZfx1a9+lTPOOAOAnXfemUwmw5lnnsmll16Kvo6iCpZlYVmllYg0d9gcsEMNj729ghc/aO9pH1cX54AdamjuKP1yjEIIIYTYtha2ZfokTWuk8g4L2zLsGt9Klcn84TH+z/vtB1/4AkyaBBdfDLESK1QhSpICPmzNoOsatWVhXE9h6BqZQpEPWzOoMTVBh9ivwHqcwuEwe+yxB0899VRPm+d5PPXUU+yzzz7rvE82m+2THBmGn6EqNRBGRvo0U+Pvby1jSHmEQ8fXsP/Yag4dX8OQ8gh/f2sZmln6XZVCCCGE2LYy/Uye72//ZlEK7rsPdtkFWlv9Nk2Dhx6CH/1Ikiax0TIFl0jIIGwauJ7C8fzhemHTIBLSt87xu4UFWlXvggsu4JRTTmHKlClMnTqVG2+8kUwm01Nl72tf+xrDhg1j+vTpABx11FFcf/317Lbbbuy1117Mnz+fyy67jKOOOqongRoI7KIibJrMWdlN3vHwlL8ImGXq1CQs7OLASQKFEEIIsW3E+1ngtr/9m+y99+Db34ZnnvG3f/5zuO46/+cBMB9FlBZTh4hh4KLQdR1DeZi6geu6GPjVpUtdoInTCSecQEtLC5dffjkrV65k11135YknnugpGLF48eJePUw//OEP0TSNH/7whyxbtoza2lqOOuoorrnmmqBewmYJGzqeUmRsB1cBChwNHNejKh4mbAyAI0cIIYQQ29So6jjJiEl7pkC26PYMdYqFDKriYUZVx7fME6VScOWVfrEH14VIBH7wA/je97bM44vtUjIcoroszLxVadIFF88D04BYyGCHugTJcCjoEPsVaOIEcO6553Luueeuc9+zzz7ba9s0Ta644gquuOKKbRDZ1lWfDJOwTDTNr9ppGP73+ACZHCeEEEKIbas8HmbvMVU8/MYy2tJrC0HoiTD7jKmmfEvMb7r3XrjwQlgzB/0LX4Drr4empk/+2GK7pgNp26U9UyRbdHuq6uVDHmnbHRAV6wJPnLZHOorquAUUyBRcHKXQlEbcMqiOh9EHRCV7IYQQQmxL+YJLZ7bIpyfWsqzTJm0XSVohGiosOrIF8gWXyCcdrvfCC37StMMOcNNNMG3alglebPdynsfCtjStGZt80fOrRWiQDeksbEuTGwDrf0niFABT04iETOatamd559oKekMrLIaNq8OUccNCCCGE+JiWtE0qV+SJd1eyMrX2/GFI0uKzk4bQkrZprNrEYg2dndDdDY2N/vbVV8Po0f7cphKrSiwGtnShyLL2PPVlFsloqGfEVVfWb08XikGH2K+B0Cs26GimzosftIJSjK2LM6Ymzti6OCjFix+0og2E2XFCCCGE2KZSWbtP0gSwMuW3p7KbsJyJ58Edd8C4cXD66X71PICqKrjoIkmaxBanaRqj6+KsShd5dVEnry/u5JWFnaxKFxldF0cbAB0H0uMUgPZMAaWgM+ewrGvtGOV4WKe2zJ/0KYQQQgjxUSu68n2SpjVWpmxWdOXZafhGPNAbb8C558LLL/vby5b5pcZra7dcsEJ8TCxkkrZdunO9e5a6c0XStkssVPppSelHOAh5CtrSBcKGTrzM7FlTruh4tHXbeDLFSQghhBAfY7uKkKFRdPueKIQMDXsd7b20tcGll8Jtt/k9TImEXz3vvPMgVPoVzcTAppQiGtKYPCxJOGTgra4KaRdd0AbGmqySOAUgGTFJREK0pPPwsQtHtYkIyYi8LUIIIYTorTxiUhW3aM/YvZKnkKFRFbco39D5w1tvwSGHQHu7v33yyfCzn8HQoVs5aiF8yoOdh1fyxocdLG/LgAeaDtUJiykjK1GlXxtCEqcgxEIGU5sqeXlhO22ZtZlTddxi6qhKYiEpSS6EEEKI3sYPSVKbCKNrUHQ9PE+h6xohQ6c6Hmb8kOT67zxhgj8Ub9gwuPlmOPDAbRe4EEBlwmRFVxbPU1TGwj3rkHmeYnlXlkPG1wQdYr8kcQpA1i4yviFBwfXozjs4SmFqGmURk/FDEmTt0q8qIoQQQohtqzYZ4dg9hvHwG8toSRcwVteSqo6HOW7KcGqTkbU3bmmBG2+EK66AcNj/euIJGD4cTDn9E9tewfHIFT1Cpo6Ghut5GIaOUop80aPglH6Xk/zlBEDTdVpTWXYfUQFoZAsOMcsEpVjRmWZExSaWEhVCCCHEdmHy8EoaklHmrEyRsl2SluH3RK1JmhwHZsyAyy7zS41XVfkL2oIsYisC1ZEpUBkJ05Ut0pop4CkPXdOpjoeoiITpGADF0SRxCkCZZdJQkeAf7zWzuC2Lh0JHY0R1jMN3qqfMkrdFCCGEEOtWm4z07l1a4/nn/Wp5b73lb++2G+y777YNToj1MA2d9myepuoYTdUatuMRMXUUivZMHtMo/eV45Aw9AEqDZ+a20Ja2KYuYKKXQNI22tM0zc1vYoS4RdIhCCCGEGChWroTvfx/+8Ad/u6ICrrkGzjrLX2FUiBKQDIcYVhHjP3NbWJFa27vUkAxz0LhakuHSr+woiVMAWtMFFrZm6M4XcVxQKDQ0TAMKrkdruvS7KoUQQghRIs4+G/72N39tkzPO8JMmWZNJlBhHU3Rmi9hu73bbhc5sEUeTcuRiHfKOi1NUHLpjHaahr+6qNCi6Li/OayfvuP0/iBBCCCG2X54H+uqhTdOn+8UgbrgBpk4NNi4h1qMz5/Cv2S00VkZprIziKdA16MoV+dfsFg6ZUB90iP2SxCkAybDBpyfV8/y8VhZ35HraR1RG+fSkepJh6VYXQgghxDosWwYXXQQ1NXDTTX7bhAnwwgvBxiVEPwqOR5llsKgt22dfRdQcEFX1Sn8W1iA0pNJi7spuUvkidWVhahNh6sssUvkic1d2M6TSCjpEIYQQQpSSQsFfsHbHHeG+++A3v4Hly4OOSoiNFjN1GsqjJD+2UHMyYtJQHiVmln5aIj1OAVjSZlOftFiZyrO8K9/TPrQ8Qn3SYkmbzdTRAQYohBBCiNLxr3/Bt78Nc+b42/vs4y9iO3RosHEJsQmGV1kkIwbpSIiG8gieUuiaRtZ2SUYMhleVfsdB6ad2g1DOcXl5QTuWqbPbiHJ2aSxntxHlWKbOywvayckcJyGEEEKsWAHHHQef+YyfNNXVwV13+WXHd9896OiE2CQfrspy8l4jqEtafNiWZXF7lg/bstQlLb6y90g+XNV3CF+pkR6nAERMg3TBoTNXxG1d225oYBoaEVPmOAkhhBDbPdOEp57yS4qfey5ceaVfalyIAUgzDe55aQGn7TuGbtulO18kGQmRsAzufvEDTthzVNAh9ksSpwDUJEyaamIsWJUhZGgoQANcT9FUE6MmIW+LEEIIsV169dW1lfFqa/0eplGjYPLkQMMS4pMaW2MxojrJLc9+gO14eJ5C13UsU2NiQ5KxNTJUT6xDJu3whV2HMbomTt5R2I4i7yhG18Q5dtdhZNJO0CEKIYQQYltauBA+/3nYay949NG17Z//vCRNYlDI5BWjamLkCy4LWrMsas+xoDVDvuAyuiZGJi/rOIl1CEfCPP+/Dzl61wbyRUW24BILG0RCGv+du5JT9tkh6BCFEEIIsS3kcvDTn8J110E+7w/PmzMHjjoq6MiE2KK6ix6Pvb2MKU1V7DbCI+94REwdQ9f5+9vLGFNbFnSI/ZLEKQDZQpEhFQnue20ZSz6yjlNjZZS9R1WSLRQDjE4IIYQQW51Sfs/Sd7/r9zYBHHKIvzbTxImBhibE1tCWKZCyFc3dOSIhE8f1cJUiV7BJ2Yq2TCHoEPsliVMAHE/x3rIUI6qiTB6exHEVpqHRmS3y7rIUe4+qDjpEIYQQQmxN554Lv/61//Pw4XD99X4FPU0LNi4htpKQprF7Yzmzm9N0ZNJ4KHQ0KuMhdm8sJzQAjn1JnAJSl7RYkcqzqC2LWn3gxCyDhmQk6NCEEEIIsbUdcQTcfjtceCFceikkEkFHJMRW1VAZoTVTJJUrYuigKw1N00jlirRmijRUlv45sCROAYhHdNK2Q3u6gOMplPIvMOWLLmWWSTwiNTuEEEKIQUMpePhhyGbhq1/12448EhYs8HubhNgOdGaL1CTCfNiqszyV72kfmoxQWxamM1v6U1UkcQqA62qkbZd80SVb9HraYyGdjO3iuqXfVSmEEEKIjTB7Npx3HvzrX1BeDtOm+QvZgiRNYrvSbTu8tqCDqGWwy/ByPAW6BqlckVc/6BgQU1UkcQpA3nEpOi7hkE40bPb0OLnKo+C45B036BCFEEII8Ul0d8PVV8MNN0CxCJblJ1AyJE9sp0xDZ1XaRs+C0aWtPf/1FJ7n7y91kjgFoOgqKuNhkrEwGn4Pvq5reEphaP5+IYQQQgxASsH99/tzl5Yv99s+9zm48UYYMybQ0IQIUjSkM7I6ysK2HI7X+1x3VHWUaKj0E6fSj3AQSoQNKmNhXE9hOx75ootddHE9RWUsTCJsBB2iEEIIITbHvHnw5S/7SdPo0X7J8UcflaRJbPeUpzhoXC2jqqNo0PM1qjrKp8bVorzS7ziQHqcAxCyDyphJwfXnNxVdRcjQAUVlzCRmSeIkhBBCDBjFIoRC/s/jxsFFF/lD8r73PYiUfqUwIbaF8miYrqzNTkOTTGmqouh6hAydXMGhM2tTHg0HHWK/JHEKQNFRlFlh3l+Rpj1TwFMKXdOoiocZW5Og6JR+xi2EEEJs95SCe+6BH/wAnngCdtrJb//JT4KNS4gSNWFoBS/Nb2VxRx7PU+i6RnXUZN+xNUGHtlEkcQqAozz++0ErK7pyaOgoFBoa3XaGguuxR1NF0CEKIYQQYkNmzvQXsX3hBX/75z+HO+8MNCQhSllb2qYzn+ewCXXkXEW24BIPG0QMjeXdWdrS0uMk1iFX8FjcnkV5gOaCwh/kqWBxe5ZcwevnEYQQQggRiI4OuOwyuPVW8DyIxfzt888POjIhSptSNFYkeHZ2Cy2ZAp7y0DWd2niYT+1Y6/fgljhJnALgKI+ySIhcwcHQdb+qngaO5xENmzhKEichhBCi5Nx7r58gtbT428cf7/c0NTYGG5cQA8CQygg//9d8Zi7u5KNnujrQkilw0afHBhXaRpPEKQAhTWenhjJmrexmVXehp72uLMyEIWWENCl2KIQQQpSc5mY/aZowAW66CQ49NOiIhBgwVnTZLFiVZmJDGYmoiespTF2nO1dkwao0K7rsoEPslyROARhSbpEruNQmLMbWJXA9haFrdGWL5AouQ8qtoEMUQgghRFsbLFsGkyf729/+NpSVwamnrq2iJ4TYKN35IpMby1nclmV5V85fAFeHpBVicmM53fli0CH2SxKnAHRninxul6H8+fWlvLqwvad9wpAkR+06lO5M6R84QgghxKDlunD77XDppVBTA++8A+Gwnyx94xtBRyfEgFQbj7CiM8/yVJ7CRypIp22XkKFTGy/90v2SOAUg43j8+/0V7NZUwQHjasgXPSIhnXTB4V/vreDzuwwPOkQhhBBi+/Tyy361vDfe8LeHDfMXs21qCjQsIQa6sKVTcL1eSRNAwVEUXI+wVfpTVSRxCoACFrfmGFkVp2h4uK6Ha2gox2NxW47SrykihBBCDDItLXDxxXDHHf52Mgk//jF861tgyumSEJ9Uc2eeycOTJC2T7oLrF0fTNRIhnVG1cZo780GH2C/5JAhAPKxz1G5DeWZ2C0s6cnirq+o1VkY5atehxMOln3ELIYQQg8aiRbDbbtDZ6W+feipcdx3U1wcYlBCDi2kYdGWL1JdHqFEKx1OYuoahaXRmC5iGEXSI/ZLEKQDxSIi3l3axsC1D5iNrNjltGaqXhdmzqSrA6IQQQojtzMiRMHWq3+t0882w775BRyTEoNOQtMgVPd5b0Y2maaBA08BTitE1cRqSpV8cTRKnAHTlHN5b3k11PEx90sDzPAxdp+i6vLesm66cE3SIQgghxOC1ciVcdRVcfTVUV/tnb3/8I1RUwAC46i3EQKQ0lzF1cVZ126xMrR2WNyQZYYe6BEpzA4xu40jiFID2tM3I6hipfJGiq1BoeIAVMqgti9CeLv069kIIIcSAUyz6PUpXXAHd3X7brbf636urg4tLiO1AR3eRFZ05hiSjDK+M9gzVc1xY3pWlo7v0q0pL4hSAZNQkX3RJ5YrYjufXsdfAMnXChk4yKm+LEEIIsUU9+6xfLe+99/ztPfeE008PNCQhticuGnNWpqmKh4laJp6ncHWNrO3wYVuBz+2sBR1iv+QMPQAVUQtXKToyBTTdP0g0IGs7VMbDVERLf4ynEEIIMSAsWwYXXQT33edvV1f7hR9OPx10KcYkxLZiaDCyOk5zt022WOipqqeUYmR1HKP08yZJnILQkbHZdXg5Odvhw461YzxHVkbYtbGCjowM1RNCCCG2iOuu85MmXYezz/ZLjFdJESYhtrWwoTOuvozm7jxL23M97cOrooyrLyNslP6FDEmcAqCANz7sYGR1nJ2GlfeM8UznHd5Y1M6eIyqDDlEIIYQYuPJ5iET8n6+8EhYu9BOm3XYLNCwhtmearvHWkk6iIZ3dR1bgef71jO58kbeWdLLP6NK/oCGJUwAiYYOiq3h3eRe6rvfMcfI8j2QkRCQsFX2EEEKITbZ4MVxwAaTT8I9/+P9cq6vh738POjIhtnt20cUwdJZ25VjQmu1pj1smI6vi2EWpqifWwS66jG8o441FnbSmCz3tNfEwOzaUDYgDRwghhCgZtg0//zlccw3kcn5J8XffhZ13DjoyIcRqrgfpXJHqWJjahD/f39A0PE+RzhVxvf4fI2iSOAWg4CoytsPxewzDUZAvekTDOgbw9vIuCq4KOkQhhBBiYHj8cfjOd2D+fH/7wAP9kuOSNAlRUkwD4hGT5u48rqd6RlwZukZ9WQRzAAy4ksQpAFWWwaET6nhtUTudGQfX8zB1nfK4yaET6qiyBsCRI4QQQgSptRW+/nV45BF/u6HB73U66ST/bEwIUVKiIZOquElrWqPgKRQKXWmEDY2qeIhoqPTTktKPcBAqT4T4+/vNvLygnc6s09NeETMxNZ2JU4cHGJ0QQggxAJSVwaxZYJp+j9Pll0MyGXRUQoj1sB2P8kiIkdUxbMfD9RSGrmGZOuURE9sp/bF6kjgFoCXt8MrCdvIFj4ipo/DXccoXPF5Z2M5nJg4JOkQh+pUvuLSkbWzHwzJ1ahOWFDYRQmw9SsE//wmHHAKhEFgW/P73frI0cWLQ0Qkh+qGUIltwyNgOCg1PgacUjuuQtXSUKv2pKpI4BaA9UyCVc7BCOqauo1BoaDieRyrn0J4p9P8gQgSopTvPrBUpCs7aD7mFZpoJDUlqyyIBRiaEGJTmzfN7lf7xD7jhBvjud/32vfcONCwhxMYzdI0lnTYrU3mKjoLVXQchU6Pg+r1PpU4SpwCETZ24ZZJ3XPJFxx/jiYZhaMQtk7BZ+guAie1XvuD2SZoACo5i1ooUZZaU1BdCbCGZDFx7rT93qVDwe5qy2f7vJ4QoOS6KjkwR11NEw2uX47Edz29HepzEOtSXWTQkLeasSqMUKBQe4CrFqKoY9WVW0CEKsV4tabtP0rRGwVG0pG0aq2LbOCohxKCiFDz8MJx/PixZ4rdNmwa/+hWMGxdsbEKIzdKdd9mhLo6Hh4aO6ylCho6rXAx0uvOlvxyPJE4B0BQcuGMt6YLDwrbc6lbFqOooB+5Yi1b6CbfYjvU3eXMgTO4UQpS4H/wArrvO/3nkSLjxRvj856VanhADWJllUJMIs7A1Q7pQQHmg6ZAIG4yqiVA2AKpKS+IUgLaszcqOHLs1VrJnUzVFzyWkGziux8rOPG1VdtAhCrFeVj9DSfvbL4QQ/fryl+Gmm+DCC+H//g9i0ostxEBXHQ/Tki7QkSsSMvziaLoGHbkiZekC1fFw0CH2SxKnABQ8eGp2CzsPS1IeD+O4CsdQdGYKvLMsxZSmqqBDFGK9ahMWC830OofrhU2N2oQMNRVCbAKl4P774YMP4NJL/bZJk2DpUqioCDQ0IcSW05VzqCsLY+oaHgrHhZChoQFV8RBdOaffxwiaJE4BiJgawyqjfNiWw+zKr54cp+E4HsMqo0RMGYogSlckbDChIdmnQETY1Jg4NCmFIYQQG+/dd+Hb34ZnnwXD8IfjTZrk75OkSYhBJVcoomkarWmbrryDp8DQIBkxqU6EyRWKQYfYL0mcAlAeMZk6qpL/zmtlRU/iBA3lEaaOqqQ8Im+LKG21ZRHKrJCs4ySE2DxdXXDllf5wPNeFaNSf1zR2bNCRCSG2kqhl8v7ybtIFh5CurU6cNLryDu8v7+bg8bVBh9gvOUMPgFIazak8cctgh7oyPOWP8VR4NKfyKCU9TqL0RcKGVM8TQmwapeAPf4Dvfx+am/22L3zBX5tp5MhgYxNCbFWOpxE2NTo6i2RsZ80yTsQtk6pYCMcr/fNfSZwC0JEr0poukLE9Cq7T0+MUNnRaV0+aE0IIIQadtjZ/aF4q5ZcV/9Wv/DLjQohBL190KLoKlEIDlAYagFIUXUW+KHOcxDo4nses5d1UJ8KUWSaep9B1jYztMGt5N85uUs5ZCCHEIJFOQyLh/1xTAz/9KXR0+Gs0WVJMRojtRcjQaOm2iYUNyqNhFAoNjaLr0tJtEzJKv8dJ6gYHwDIMasosLFP3v0IGkZCBZep+uyHzRIQQQgxwnge/+x2MGgWPP762/ayz4OKLJWkSYjtjGQYjqmIUHI/2jE17pkB71qbgeIyoig2I81/pcQpAPGyw/7hqXpjbyqwV3T3tDeUW+4+rIS4T7IUQQgxkr78O554Lr7zib8+YAUccEWxMQohAeZ7HDkPi2K5HV7aIpxS6plEeCzFuSALPK/0RV5I4BUDToDNt01AepbrMougqQoZOWNfoTBdkYXQhhBADU1ubXx3v9tv9QhCJhF8977zzgo5MCBEwy9TJF1wakhaNVVEcVxEyNIqOR77gYJmlPxBusxKnP/zhD8yYMYOFCxfy0ksvMXLkSG688UZGjRrF5z//+S0d46CTsR0qomEs00TTNIquRzik47mKaEj3K40IIYQQA8n998O3vgXt7f72l78MP/sZNDQEG5cQoiQUXaiOhVnSnqI9U+gpjlYVDzOiKkrRDTrC/m1yanfrrbdywQUXcMQRR9DZ2Ynr+q+yoqKCG2+8cUvHNygZho6DYvbKFC8uaOPVRe28ML+N2StTOCgMo/QzbiGEEKKXaNRPmnbeGf7zH7jnHkmahBA9isrlP/PaiIR0Jg0rZ8LQJDsPryAS0vnP3DaKqvQzp00+Q7/pppu4/fbbufTSSzE+MolrypQpvPPOO1s0uMHKNHTmLu8mHgkxpiZOU3WcsbUJ4pEQc5d3Y0riJIQQotStWgXPPLN2+6ij4OGH4c034cADg4tLCFGSbAfqkxE6MgXeXd7FrBUp3l3WRUemQH0ywkAYcLXJQ/UWLlzIbrvt1qfdsiwymcwWCWqwKzouDVUxZi7u9LsqWd1VGQuz64gKik7pZ9xCCCG2U47jF3u47DL/n9fcuX6ZcU3zF7MVQoh1iId1XKVY2pXvNS0lbpkkY2Hi4dLvONjkCEeNGsXMmTP7tD/xxBNMmDBhS8Q06CkUK7vydOWK5Ioe+aJHruDRlSuysiuPQgUdohBCCNHX88/DlCn+IradndDUBK2tQUclhBgANKXRlraxix6OR8+XXfRoS9toqvSro21yj9MFF1zAOeecQz6fRynFq6++yp/+9CemT5/Ob3/7260R46BTdGHW8hThkE59MtwzOc52PGYtTw2IyXFCCCG2IytWwPe/789bAqishGuvhW98AwbA2itCiOClC0U0DXYdXkEkrPdU1csVPDpyNulCMegQ+7XJPU5nnHEGP/nJT/jhD39INpvl5JNP5tZbb+WXv/wlJ5544iYHcMstt9DU1EQkEmGvvfbi1Vdf3eDtOzs7Oeecc2hoaMCyLMaNG8fjH11YbwBQSlEeDVEZDTMkGaU+GaWhPEZlNEx5NIRS0uMkhBCiRHR2wsSJftKkaXDmmf7wvLPPlqRJCLHRNDQmNCRZmcrx2qJ23lzcwauL2lmZyjGxIYnGIOtxchyHP/7xj0ybNo0vf/nLZLNZ0uk0dXV1m/Xk999/PxdccAEzZsxgr7324sYbb2TatGnMmTNnnY9ZKBT49Kc/TV1dHQ8++CDDhg3jww8/pKKiYrOePyimpnHQ+BpemN/GzKVdPe0jKiMcNL4WUxZyEkIIUSoqKuDkk/1FbW++GfbcM+iIhBAD0NDKCB+8kiZtOyQsv6NA1zTStsP8VWm+uPuwoEPs1yb1OJmmydlnn00+nwcgFottdtIEcP311/ONb3yD0047jYkTJzJjxgxisRh33HHHOm9/xx130N7ezl//+lf2228/mpqaOOigg9hll102O4YgVJVZLGrLgaYxqjpGU1WUUdUx0DQWtWWpKrOCDlEIIcT2aulSfw2m2bPXtv385/DSS5I0CSE2W3u6yIjqGKah09xtsypdYGW3jWnojKiO0Z4ehEP1pk6dyv/+979P/MSFQoE33niDww47bG0wus5hhx3GSy+9tM77PPLII+yzzz6cc8451NfXM2nSJK699tqetaTWxbZtUqlUr6+gdWZtkpEQpq6RKThkCi6ZgoOpayQjITqzdtAhCiGE2N4UCvDTn8KOO8If/wjf/e7afdEo6KVf8UoIUboyBYcFLRnqk2GmNlUwZUQFU5sqqE+GWdCSIVMo/Xrkm1wc4lvf+hYXXnghS5cuZY899iAej/faP3ny5I16nNbWVlzXpb6+vld7fX09sz96lesjFixYwNNPP82Xv/xlHn/8cebPn8+3vvUtisUiV1xxxTrvM336dK666qqNimlbydoenVmbUTVxDF3DcT1Cho7jKTqzNlnbCzpEIYQQ25N//cuvlDdnjr+9774wfXqwMQkhBpWQobO8M8fOwypIRkyKnkfIMEjlirzT2kloAKxjusmJ05oCEOedd15Pm6ZpKKXQNG2DvT+flOd51NXVcdttt2EYBnvssQfLli3jZz/72XoTp0suuYQLLrigZzuVStHY2LjVYtwYMctEAfmiS9g0cD0FKGzHRa3eL4QQQmx1ixfDBRfAQw/523V1fq/TV78qPUxCiC0qEdL57KQGXpjfSkva7qkqXZuw+OykBhKh0v/M2awFcLeEmpoaDMOgubm5V3tzczNDhgxZ530aGhoIhUIYH6niM2HCBFauXEmhUCAcDve5j2VZWFZpzRlKhHSaquO8s6yLTMHF8/z/T/Gwwc7DygfEgSOEEGIQeOABP2kyDDj3XLjqKigvDzoqIcQgZIVNQFEVDxEyDZTnoes6CUtHQ63eX9o2OcKRI0dukScOh8PssccePPXUUxxzzDGA36P01FNPce65567zPvvttx9//OMf8Vb/ogHmzp1LQ0PDOpOmUmU7Hqau4SrIFlyUAkODSMjA1DVsR4bqCSGE2Eo6O/1KeQDnnQfvvef3Ou28c5BRCSEGuXzBxVOKsXUJTE2n4HqETR3H83CVIl8o/YVMNyu1++CDD7jxxhuZNWsWABMnTuQ73/kOY8aM2aTHueCCCzjllFOYMmUKU6dO5cYbbySTyXDaaacB8LWvfY1hw4YxffU4629+85vcfPPNfOc73+Hb3/428+bN49prr+01bHAgUJrG+yu6qIyGGJK0cFyFaWjYRY/3V3Sx35iaoEMUQohBLV9waUnb2I6HZerUJiwi4UG+JtGCBXD++TBvHsycCeGw/3XnnUFHJoTYDtiuh130WJnKU3AVnqcwdJ2QAUOSEWy39DsONjlxevLJJzn66KPZdddd2W+//QB44YUX2GmnnXj00Uf59Kc/vdGPdcIJJ9DS0sLll1/OypUr2XXXXXniiSd6CkYsXry4p2cJoLGxkSeffJLzzz+fyZMnM2zYML7zne/wf//3f5v6MgKVL7qETIP5q9J05NaWXqyMhhhdFydfLP2MWwghBqqW7jyzVqQoOGsXG19oppnQkKS2LBJgZFtJLgc/+Qlcdx3YNpimX1r8oIOCjkwIsR0xdY103q+s155de/5bFQuRCJuYeumvY6oppVT/N1trt912Y9q0aVx33XW92i+++GL++c9/8uabb27RALe0VCpFeXk5XV1dJJPJQGL42/+Wct0/ZtHcXQAFCvy1kjWoLwtz8eET+PxuwwOJTQghBrN8weXVRW29kqY1wqbG1KbqwdPzpBQ88ohfVnzRIr/tkEPgpptg4sQgIxNCbIce/d8yrntyFiu6bD6aI3kKGsotLp42gaN22/aL4G5KbrDJVQhmzZrF17/+9T7tp59+Ou+///6mPtx2Sam185k8/MTJw8/EIyGDTUtlhRBCbKyWtL3OpAmg4Cha0oNkHb10Go48Eo45xk+ahg/3C0H8+9+SNAkhAtFtFzE0nWTEJGzqhAwdy/S3DU2n2y79BXA3eahebW0tM2fOZIcddujVPnPmTOrq6rZYYIOZXXRoKI9ScBVp2+kpx5iwTBoqotjF0l8ATAghBqL+iu8MmuI88bi/oG0oBBddBJde6rcJIURAwoaOqzwipk7cMlEoNDRc18NVHuHBuI7TN77xDc4880wWLFjAvvvuC/hznH7yk5/0Wi9JrF80bGA7LuWREDUJC0+BrkHR8bCLLtHBMkxECCFKjGVu+B9zf/tLllLw8MP+ULzKSv9q3IwZ4HkwblzQ0QkhBPGwQU3cYn5LutdFKsvUGVubID4Azn83OXG67LLLKCsr4xe/+AWXXHIJAEOHDuXKK68ccNXtglIRDdNQHmHeqjS27fb0OJm6RkN5jIrowCmtLoQQA0ltwmKhmV7vHKfaRGmt+7dRZs3yy4r/+99wzjlw881++9ixwcYltprtsiqkGPAipsHYugRduSKduWLP+W9FNMTYugQRs/SP4U1OnDRN4/zzz+f888+nu7sbgLKysi0e2GDWnS0waVg5GdulM1fE9RSGrlERDTFpWDnd2ULQIQohxKAUCRtMaEj2qaoXNjUmDk0OrJPP7m748Y/hhhvAccCyQIbMD3rbXVVIMWh0ZArEwgaNVVFqihaeUuiaRjSkEwsbdGRK//x3kxOnhQsX4jgOO+ywQ6+Ead68eYRCIZqamrZkfINSwVWs6Myw79hqHE+RK7jEwgaGrrG0I019fABe8RRCiAGitixCmRUauFfslYL77vPnLi1f7rcddZSfQG3ieopiYMkX3D5JE/iFTWatSFFmhQbOcSy2O0WleHlBB1OayimPhsk7HpGQQVfW5uUFHUwaWh50iP3a5MTp1FNP5fTTT+9THOKVV17ht7/9Lc8+++yWim3QqoqHqYxZvPxBG5mii+MpQrpGLGSw87AkVXEZqieEEFtTJGzQWBULOozN87OfwZr1C0ePhl/9yq+gJwa9jakKOWCPazHoJcIGk4Yl+e+8Nlal7Z71eOoSFlObqkgMgKR/k2fB/u9//+tZ+Paj9t57b2bOnLklYhr0PGBJh83Szhwru2xaUgVWpgos7cyxpMNmkNR0EkIIsTWcdhoMHQo/+hG8954kTduR7aYqpBiUEtEQHVkbDSiPhEhGQlREQmhAe9YmEQ0FHWK/NmuO05q5TR/V1dWF67pbJKjBriNbZN6qbtK2S77ooVDoaFghnXmruunIVgcdohBCiFLgeXDPPfDss3DHHX5bbS188AFEZD7L9mbQVoUU24W2bhsrZNBYHQMFrqcwDQ2Fv75pW3fpr6O3yYnTgQceyPTp0/nTn/6EYfhdaq7rMn36dPbff/8tHuBgZLsuyzpzdGSLvRa71TTIF11sSUCFEELMnOlXyXvxRX/7hBNg2jT/Z0matkuDsiqk2G4o/ArSrd02qfzaqnrJSIjKWIh1D0ItLZucOP3kJz/hwAMPZPz48RxwwAEA/Pe//yWVSvH0009v8QAHI0PXyaxe+LbXQaIgYzsYulwxEkKI7VZHB1x2Gdx6q9/jFI/72wcfHHRkImCDqiqk2O5ETIM3F3UQCRlUxS2/x0nXyNoOby7q4IiJDUGH2K9NTpwmTpzI22+/zc0338xbb71FNBrla1/7Gueeey5VVVVbI8ZBJx4yGFEVY1FbFsdb+8Fn6hojqmLEQ/LBJ4QQ2x3PgzvvhIsvhtZWv+2EE+DnP4fhw4ONTZSMAV8VUmy3ip7H8OoY7ekCtuOvY+p6GrquMbw6RtEr/Tl6m5w4gb/g7bXXXrulY9lu6BpMHVVFzDLozBTxlN9WEQ8xaWg5uhZ0hEIIIba5QgGmT/eTpokT4aab4JBDgo5KlKABXRVSbLdc12PikCQzl3TSkrZRCnRdoyYeZuKQJK47iBKn1tZWMpkMI0eO7Gl77733+PnPf04mk+GYY47h5JNP3ipBDja6UsQtg8pYmIQV6lkAN2RoxC0DXQ2EUZ5CCCE+sbY2KC8H0/TnLd18M7z/Pnz72xAq/QpTQgixsRLREAta09SVWYysjvvL8Rg6WbvIgtY0+44p/eJoGz2Z5tvf/ja/+tWverZXrVrFAQccwGuvvYZt25x66qn84Q9/2CpBDjbxWIjWlI3nKlxP4XgerqfwXEVryiYek3+WQggxqLkuzJgB48b5c5nW+Oxn4YILJGkSQgw6nquIh03eW97Nv2c388ycVfx71kreW95NPGziuaXfcbDRidPLL7/M0Ucf3bP9+9//nqqqKmbOnMnf/vY3rr32Wm655ZatEuRg09xl05ErkrYd8kWXoqPIF13StkNHrkhzV+mXYxRCCLGZXn4Zpk6Fb34T2tvhwQdBRhoIIQa5rOPSmimQLToUHI+i42E7Htmi47c7pV9VeqMTp5UrV9LU1NSz/fTTT3Psscdimv5ov6OPPpp58+Zt8QAHI1cpZq/sZs6qNAtaM3zQmmFBa4Y5q9LMXtmNK/9AhRBi8Fm1Ck4/HfbZB9580x+i96tfwVNP+TV5hRBiEFMK5qzsRtehtsyiNmFRW2ah6377QDj93ejEKZlM0tnZ2bP96quvstdee/Vsa5qGbUtPycbQNY1swaUuYdFUHaepOs6omgR1CYtswUWXf6BCCDG4/OUv/rC8O+/0t087DebM8ecymZtVp0kIIQYUTYPyaAilwHY8bNfFdjyU8tsHwunvRn9a77333vzqV7/i9ttv5+GHH6a7u5tDPlLtZ+7cuTQ2Nm6VIAebiKmz16gqFrZl6coVe6qKhFa3R2TlbyGEGFzGjIHubth9d78AxD77BB2REEJsUxHDYOdh5bRmbDT8FRgMAzwFNXGLiFH6JfU3OnH68Y9/zKGHHso999yD4zj84Ac/oLKysmf/fffdx0EHHbRVghxsFFAZC7G0Q8NWCk+B5ilCIZOqAbJyshBCiA1YsQKefRZOOsnfnjwZ/vMfP2EaACcHQgixpZVFTRoroyxpz9CWKeIpha5pVMdDNDZWUBYt/d73jY5w8uTJzJo1ixdeeIEhQ4b0GqYHcOKJJzJx4sQtHuBgFDF1lnfmKLoeuq6heQpN1yi6Hss6c9LjJIQQA1Wx6K+/dOWVkM36CdNOO/n79t8/0NCEECJItuMxZ2U32aK/cPOadUyzRY85K7rZc2RV0CH2a5NSu5qaGj7/+c+vc9+RRx65RQLaHmQdl/ZskeWdOdKFtYt9JcI64ZA+IKqKCCGE+Jhnn4Vzz4X33vO3p071x6IIIYSgJW2zuCOLwp+ioq1OnFylWNyRoyVd+rUSSr9PbBAquooVnXkmN5ZTGQvjuP4CYO1Zmzkr0hQHQB17IYQQqy1dCt/7Htx3n79dUwPXXecXgNBlBIEQQoA/l6m9u8iI2igJK4TreRi6TtousrglhzcATn8lcQqAgcbBO9by4vx2Xkx19LQPTUY4eMdaDAZAWREhhBBQKMBee8Hy5X6S9M1vwo9+BFWlP+RECCG2papoiMkjk3zQkmVJe65nqF7MMpk8MklVtPQX/pbEKQBxy6QlZVNwXRKWASg0NAquS0vKJm7J2yKEEANCOAwXXggPPeRXy9ttt6AjEkKIkpSImJRHTKKmTtgI91SV1lGUR0wSkdI//5UxBAHIFR267CLJSIiahEV1PEJ1wiIZCdFlF8kVnaBDFEIIsS6LF8Nxx8GTT65t+8534L//laRJCCE2oDNboK4sQjRkkM47pO0i3bki0ZBBXVmEzmwh6BD7tVGpXSqV2ugHTCaTmx3M9qLgeNgFj4LroWtaTzlGRym/3ZHJxEIIUVLyefjFL+CaayCXg1mz4J13/OF5Ul5cbGP5gktL2sZ2/OpktQmLSFiOQ1Haip7iuTlt7LtDNcloiLzjEgsZdGaLPDenjZ2GlgcdYr82KnGqqKhA28jlfF1XKsL1Z02S5ClF0fVXTNY0MHS/XR8ISycLIcT24vHH4bzz4IMP/O0DD/SH5UnhBxGAlu48s1akKDhrZ9IvNNNMaEhSWxYJMDIhNkxTcNCONby8oI2lHXl/jpMOwysiHLRjDdpgKQ7xzDPP9Py8aNEiLr74Yk499VT2Wb3y+UsvvcTdd9/N9OnTt06Ug0xZJEQ8ZOC4HmHTwPUUhq5RcFziIYOySOlPjhNCiEFvwQL47nfh0Uf97YYGv9fpxBP9q11CbGP5gtsnaQIoOIpZK1KUWSHpeRIlqyIe5q0lXbSmC8QtA+WBbkBrusBbS7rYb0xN0CH2a6MSp4MOOqjn5x/96Edcf/31nLRmNXTg6KOPZuedd+a2227jlFNO2fJRDjJ2sci0SQ08+e4KFrRl/clxGoyqjjFt5wbsYjHoEIUQYlDbqKFOM2f6SZNpwvnnw2WXQVlZIPEKAf46OB9PmtYoOIqWtE1jVWwbRyXExum2HXJFl2zBpdteO0KtzDLIFV267dKf47/J5SteeuklZsyY0ad9ypQpnHHGGVskqMEuEgrx2sLl1CcjjKkro+h6hEyddK7IawtaGbvnyKBDFEKIQWu9Q52GlFHb1QqNjX7jF74Al14KX/4yTJgQULRCrGX3Mwe6v/1CBClXcGhN2yTCJhWxMJ5SGJpG0fFoTdvkCqWfOG3yAO3GxkZuv/32Pu2//e1vaVzzz0ZsUM5xsF3Fiq4c81vSLGzL8kFLhhVdOWxXkXNK/8ARIl9wWdKeZf6qNEvas+QLMr9RlL71DXUyPvgA43OfQ+26K7S1+Y2aBldfLUmTKBmWueHTtv72CxEkXddJRkOkCw5LOnIs68yzuCNHuuCQjIbQB8C80U3ucbrhhhv44he/yD/+8Q/22msvAF599VXmzZvHQw89tMUDHIzsouev2+Qp8nYRtboghBXS0dCwi3LFSJQ2mZwsBqqPD3XSsxlG3f4rRt55K3qxgAqF4Pnn4fOfDzBKIdatNmGx0Eyvc7he2NSoTVgBRCXExqmMhDF1jUTYoDph9fQ45QsOpq5RGQkHHWK/Njm1O+KII5g7dy5HHXUU7e3ttLe3c9RRRzF37lyOOOKIrRHjoBMydDqyBT5szbKoLcuH7TkWtmX5sDVLR7ZAyCj9jFtsv/qbnCw9T6KU9QxlUoq6Jx9h36MOYNRtv0QvFmjd/2AW/+cVSZpEyYqEDSY0JAmbvYuThE2NiUOTUhhClLSsXWDaTkNoqIiRLTjkCv58p4aKGNN2GkLWHiTrOH1cY2Mj11577ZaOZbuh6xrtGZvqRIiEFcJDYaDRbRdpz9joulRrEqVLJieLgcwydTTHYddvfoXqF58FIDeskbkX/5iWg6cxvkHWIhSlrbYsQpkVknWcxIATMnU+bOumIWkxsiaG63oYhk6h4PJhWzfjauNBh9ivzUqc/vvf//Kb3/yGBQsW8Oc//5lhw4bxhz/8gVGjRrH//vtv6RgHnaLjsmtjJXOa07SkCyg8NHTKoyF2rE9QdOSKvShdMjlZDGS1CYuFkRC54SNwwxYfnnEui75+Ll4kKkOdxIARCRtygUoMOJ6CJR0281elydouCtCAmGUwti6BNwDWcdrkMWEPPfQQ06ZNIxqN8uabb2LbNgBdXV3SC7WRoiGTTKGI53lEQjqRkEEkpON5HulCkWhos/JZIbYJmZwsBhyl4E9/grlze4Y6Lb7gEl5+5DkWnPO9nqRJhjoJIcTW4yjFiq48pq5TUxamJh6mpiyMqeus6MrjqNLPnDb5DOfqq69mxowZ3H777YRCaxdq3W+//XjzzTe3aHCDlRU26Mg4Hxlr72fctuPRkXGw5B+3KGG1CavP+Po15Iq9KDnvvgsHHwwnnwznnQdKUVsWYffddmDEnpNoqokzfkgZU5uqqUlIYRMhhNha7KJLbTxEyNTIFVxyjkuu4BIyNWoTIexi6Y+42uSujTlz5nDggQf2aS8vL6ezs3NLxDTotafzDK+M0J0v0pK2UcqvelubsBheGaE9nQ86RCHWa80V+48XiJAr9qKkdHXBFVfAzTeD60I0CgccAJ4HhiFDnYQQYhuzTB1XQSxkkrBMXA8M3f9Ydr2BMWJlkxOnIUOGMH/+fJqamnq1P//884wePXpLxTWoaZrOss4cjZUxxg8pw/EUIUMnk3dY1pVD00r/wBHbN5mcLEqWUvCHP8D3vw/NzX7bF78Iv/gFjJTFxYUQIijRkMmI6hhzm9MUXYVSoNAwdRhRHRsQU1U2OcJvfOMbfOc73+GOO+5A0zSWL1/OSy+9xEUXXcRll122NWIcdGIhg7JIiG7bIe+6ay6AUigqyqwQsZCcfIrSJ1fsRUm6+2447TT/5/Hj4Ve/gs98JtiYhBBC4HmKqrhFMmLTlikAfvKUjISpilt4A6A6xCYnThdffDGe53HooYeSzWY58MADsSyLiy66iG9/+9tbI8ZBJ2Ro7DikjGfmtrByVR6lQNegvjzCHiMrCBlSjlwIITbamvHOACedBDfdBMcfD+efD+HSX1BRCCG2BwXPZX5zN7qC4RVRHKUwNQ274LdPGVEedIj92uTESdM0Lr30Ur73ve8xf/580uk0EydOJJFIbI34BqWc47G4PcPwiiijahK4rsI0NAqOy+L2DLsMrwg6RCGEKH2eB3feCffeC08+CaEQWBa89hroMuRZCCFKiedBtuDQmin0DNXTNL9DoSYexhsAq5ls8n+W008/ne7ubsLhMBMnTmTq1KkkEgkymQynn3761ohx0Ck6HlnbY2lHlveXdTFrRYr3lnWxtCNL1vYoyjo4QgixYa+/DvvsA2ecAc88A7///dp9kjQJIUTJ0XWdVM6hNm4xrq6MMXUJxtWXURu3SOUc9AHw2b3JEd59993kcrk+7blcjt9/9B+XWC/T0FiRyrG4PceKlE1zt82KlL16O4cpQ/WEEGLdWlvhrLNg6lR49VUoK/MLP3zta0FHJoQQYgOU5zG5sYKU7fLOsi7eW5binaVdpGyXyY0VqAHQ5bTRQ/VSqRRKKZRSdHd3E4msXe/CdV0ef/xx6urqtkqQg46mYTseZZaJgp6Vk9es5dQzVl8IIYTP8+C22+DSS6G93W/7ylfgpz+FhoZgYxNCCNGveNikPVMgnS9iGjoKDw2ddL5Ie6ZAPDyIqupVVFSgaRqapjFu3Lg++zVN46qrrtqiwQ1WTtFlTG0Zc1amSNtOzxjPhGUyprYMZwAsACaEENuUpsF99/lJ0+TJ/vpMBxwQdFRCCCE2Us7xMHQNXdfoyhZWn/+6VMbCGLpGbgBMVdnoxOmZZ55BKcUhhxzCQw89RFVVVc++cDjMyJEj/7+9Ow+vq6wWP/7d85kzJ2060oEOjAKCoIhiEcWfXq7cKxcRkYs4gaJVUVQogjLJpBeQq+KsgDjgDGoBZajgZVZKCx3plGZOzrjH3x+7SRuSNm1ps/dJ1ud58tDz7nOSFbp7zl77fd+1aG1t3S9BjjeZpIHnecyblMXxAlzPR9dUDE3B8zwySSPqEIUQInpbt4bFHmpqwsTp5pvD/Uwf/Sjo8b8zKYQQYruC4/L8xj7mTMrQmK7H9cPiaB35Cs9v7OPkg1qiDnFUu/3Jc8IJJwCwZs0apk+fjiLLyfZa4PocPKWG57f04fo+XgD4YfJ08JQagirIuIUQYr9xXfjmN+GSS+Dss+HrXw/HDz44/NoHyrYnDZyFEGIMqagcNCVH0XZZ313E9wM0VcXU4KApNah7XnphzO3xLbv777+fTCbDf/7nfw4Zv/vuuykWi5x99tn7LLjxyjI0/AA2dJXY2Fse3OQ0pSbB/JYcljTAFUJMVA89BBdcAM8+Gz7++9/BccJS4/tIe3+Z5Zv7sN3tzRbX6HkWTM7RlE3s4pVCCCH2VmPaIJPQ6Cs56KqCryhoCrheQCah0piO/4qrPU7trrrqKhobG4eNNzc3c+WVV+6ToMa7gutzz9MbURWFQ6bkWNia45ApOVRF4Z6nN1KQGSchxESzeTOcdRa88Y1h0lRXF846PfroPk2ayrY3LGkCsN2A5Zv7KNuyx1QIIfYHPwhImjpt/RX+b10PT67v4f/W9dDWXyFp6vhBMPo3idgezzitX7+eAw44YNj4jBkzWL9+/T4JarzrKtrkyx6deQe/Y/u4Cli6SlfRjiw2IYQYc/fdB//5n9DfH+5lOu88+OpXYYSbdK9We74yLGkaYLsB7fkK0+pT+/znCiHERFd2fZ7Z0EvF9WnJmoPF0Srbxo+fve/f8/e1PU6cmpubefbZZ5k5c+aQ8WeeeYaGhoZ9Fde4Zmxr8GXqYWWRIABVAc8PhhwXQogJ4fDDw0/Po48OC0C89rX77UdVRpnRH+24EHEge/RENSo6Pm29ZRQAhcHEiQDaessUnfi//+5x4nTGGWfwiU98gmw2yxvf+EYA/vrXv3LhhRfyX//1X/s8wPGoIW1yQFMK1/NJW0aYOKkK+bKNrqk0pM2oQxRCiP1nwwa46y749KfDxy0tsGwZzJ8P+/nGkaXv+vuPdlyIqMkePVGtVAKShkZP0SEg2KGPqUJtykBlHC7Vu+KKK1i7di1vectb0LeVg/V9n/e///2yx2k3JQ2Vfzt8Cr98cgNPvdw7OD6vJc2/HT6FpCEf3EKIcci24YYb4IoroFiEBQvglFPCYwsXjkkITRmLNXp+xOV6pq7QlLHGJA4h9sZoe/SyliEzTyK20qbOlLok/RWPfMUdHM9YGlPqkuOrAe4A0zS56667uOKKK3jmmWdIJpMccsghzJgxY3/ENy5VbJ/13QWm16eYWpvE8QOMbQ3B1ncXmF2XjjpEIYTYt/70J/j4x2HlyvDxccfB1KljHkbC1FgwOTfs4tPUFRa25uSiU8Sa7NET1UxXFabUJCm7Hp4X4AUBmqKgaeG4rsa/1dFep3YHHnggBx544L6MZcLI2y5r2vKoqgqqgusF+ACuz5q2PK+dWj/atxBCiOqwbh0sXgy//GX4uKUFrr02rKAXUT/ApmyCrGXIHhFRdWSPnqhm/WWHWU0pio5Lf8UNG+CqCllLZ1ZTiv6yE3WIo9qtxGnx4sVcccUVpNNpFi9evMvn3nDDDfsksPHMC3yKjs9L7X3kK9vf5DKWypymDF4gb3xCiHEgCOAd74B//Qs0LZxxuuwyqKmJOjISpiZ35kXVsfSwRaiuQ0/RpWy7JE2dmpSO68oePRFvCUPjyfXdtNYmmdmYpuz4JAyVfNnhyZe7mdOYiTrEUe1W4vTUU0/hOM7gn3dGiejuYbXRdY2Xu0sEAdQm9cGqIo7n83J3CV2Xu55CiCo28KamKHDlleG+pv/5HzjkkKgjE6KqNWUsXlT6+fPzW+kqbL87X582ePO8ZtmjJ2LN1FXqUhaPremip+QSBAGKolCb1Dl0Si1mFST+u5U4PfDAAyP+Wewd1/Npylqs7ShSsLdvjkvoKk1ZC9eTGSchRBVavRo++Ul429vgYx8Lx975zvArZjfWpJyzqEYVx+PZTb30loYuaeotOTy3qZcjp9fJeSxiy/YC2vM2Jdsn8MOqegQBJdunPW9je+Owqp549RzXpz5l4tR5204eUFRImir1aRNH1igLIapJqQRXXw3XXAOVCjz2GPz3f0MiEbuECaScs6heazoLuG5Aa02SouPh+QGaqpAyNBw3YE1ngcOlpYmIqbztsbm3yNS6JKam4voBhqZQcX029xbJ217UIY5qtxKnd7/73bv9DX85sAFY7FRt0qRouzRnE2QsY/CNL19xKFZcapPypieEqAJBAL/+NXzqU7B2bTi2aFG4LC8RzwREyjmLalbYdmGpayo5bfiypkIVXHiKiUtTAhozFp15myDYtqpbVVAIxzVlnMw41eywkTcIAn71q19RU1PDUUcdBcATTzxBT0/PHiVYE1k2qfGmuY3cv6KD1e2Fwe0ALdkEJ85vJJuUD20hRMytWgUXXAD33hs+njYt3Mt02mmxnGUaIOWcRTVLj5LUj3ZciCgldZ2EoaGi4GxrgKsCGgoJQyOpx38h3G5F+L3vfW/wz5/73Od4z3vew2233Yamhf9APc/jYx/7GLlcbv9EOc50Fxz6Ky41KYOkqeMFPpqiYuoK/WWX7kL8yzEKISa4vr6wN5Npwmc+A1/4AqTj34NOyjmLanZAQ5pcQqev7A47lkvoHNAQ/3+DYuIydRVTU8gkdHRdwffDgquOE2BqyvgpDrGj7373uzz88MODSROApmksXryY4447jq997Wv7NMDxqOL5PPBCB8fOriObtKi4HglDo69Y4YEXOljYGn2pXiGEGCII4J//3F4Z7zWvgVtvhRNPhLlzo41tD4xWrlnKOYs4q0mbnLigmfuXbx2SPOUSOosWNlMj+5tEjBUqLtPqUqxu72B9d3FwfHpdisOn11CoDL8hEDd7nDi5rssLL7zAvHnzhoy/8MIL+L7cqdsdnudz7Jx6lm/up6vYTRCAqirUJXWOnVOPJ1X1hBBxsnx52IPpr3+FZ5+FBQvC8Q9/ONq49kJTxmKNnh9xuZ6pK1LOWcTenOYsTWmLNZ0FCrZH2tQ4oCEtSZOIPUWDPz2/FU1VmNucHVxxVai4/OlfWzl8Wm3UIY5qjxOnc845h3PPPZdVq1Zx9NFHA/DYY49x9dVXc8455+zzAMej+pTFhq4SqzsK5Ldl1wrQbelkLZ03z22ONkAhhADo74fLL4ebbiLsrmnBk09uT5yqUMLUWDA5N6xAhKkrLGzNSWEIURUsQ6MhY5HZVk7fMuS8FfHnegGu79NVcGnrLw+OqyjkkjrueCxHft111zFp0iSuv/56Nm/eDMDkyZP57Gc/y6c//el9HuB4VHQ91nUVKVQ8dlxOX6iE40VXquIIISIUBHDHHeHepW3v87zrXXDjjTBrVrSx7QNN2QSmqsode1GVpJy+qFaBD5Nz4ay+4/n421ZcGarC5JxFUAULrvY4cVJVlYsuuoiLLrqIvr4+ACkKsYeKFZeK55M0NawgGOycrCoKFc+nWAVrPIUQ41QQhEnS734XPp49G77xDTjllGjj2odeeeFZsj36yo5ceCKNgeNOyumLapY0VHIpk66iSwCDVaUtXSOXMkka8d9julcRuq7LX/7yF+644w6UbWVnN23aRD6f36fBjVeqqkAQYOkqSUMjaegkDS3clBwE4XEhhIiCosAb3wjJJHzlK2FBiHGUNI124VmewH1w2vvLPL62kxVb+lnbUWDFln4eX9tJ+w5LakS0dqecvhBxlTR1DE0haWpkEwaZhE42YZA0tW3j46Qc+Y7WrVvH2972NtavX0+lUuGkk04im81yzTXXUKlUuO222/ZHnONKTUJnUi6BrqmkEzqeH2CoYSly1/OpScT/xBFCjBO+Dz/+McyYASecEI5deCGcfjpMnx5tbPuB9HEamcxkVAcppy+qWXehgqVrJA2Vou2jAoqikDRULF2juxD/xH+PZ5wuvPBCjjrqKLq7u0kmk4Pj//7v/87SpUv3aXDjlamqvP2QyWiqypr2Aus6iqxuL6CpKqccMhlTjf9UpRBiHHj6aTj+eDj7bPjIR8C2w3HTHJdJE8iF587ITEZ1kHL6opq5wAub+7F0lekNKabWpZjRkMLSVV7Y3E81bFTZ46mNhx56iEcffRTTHLqJdubMmWzcuHGfBTaeKarCxp4SjueTSegEPihquFFuQ0+JuU2ZqEMUQoxn3d3wpS/BbbeFM07pNEyQqqhy4TkySSirg5TTF9UsbWjUZ0xWtOUpOd7gHqekoTGnOUO6CqpD7vEnhO/7eN7wNeAbNmwgm83uVRC33HILM2fOJJFIcMwxx/D444/v1uvuvPNOFEXh1FNP3aufG5X+isuDL7SzpiNPR3+FjnyFjv4KazryPPhCO/1SHEIIsT/4PnznO3DggWHzWt8Pl+S98AJcdFE40zTONWUsTH3kfaQT+cJTEsrqMFBOXwE68hU295boyFdQQMrpi9gzVIVJNRYzGtLMn5Rj3qQcCybXMKMhzaQaC6MK9vjv8TvhW9/6Vm666abBx4qikM/nWbJkCafsxQbiu+66i8WLF7NkyRKefPJJDjvsME4++WS2bt26y9etXbuWz3zmMxx//PF7/DOj1lN22dhbxvXCu3gVz6fi+rgebOwt01OWxEkIsR/86U9w3nnQ0QELF8L998Odd8LUqVFHNmYGLjxfmTxN9D5OklBWl4QZ9r3JJXRySZ2EqRDEvwWOmOCKtkfK0DFUhZLtUqq4FCsOhqqQMnSKVVCcZ48Tp+uuu45HHnmEhQsXUi6Xee973zu4TO+aa67Z4wBuuOEGzjvvPM455xwWLlzIbbfdRiqV4rvf/e5OX+N5HmeeeSZf/vKXmVWFPUV0RSFraeg6mJqKoaqYmoquE44r8c+4hRBVwt9hidXJJ8O73w033BDub3rzmyMLK0pN2QRHz2xg3qQsMxvTzJuU5eiZDTRmJm4pckkoq8NAEY+SHWBqGmnLwNQ0SrZUhRTxZxoaqzvydOQruD64gY/rh7OnqzsKmFWwVG+P9zhNmzaNZ555hrvuuotnnnmGfD7Pueeey5lnnjmkWMTusG2bJ554gosvvnhwTFVVFi1axLJly3b6ussvv5zm5mbOPfdcHnrooV3+jEqlQqWyfVPrQO+pKDWkTGY0pFmxpZ+yu312KaGrzJuUpSE1/pfLCCH2M8+Db30LbroJli2D+vpwMfkvfhF1ZLGQMLUJWT1vV5qyCbKWIX2cYmygiIft+vSVHRzPx9BUcgkDUCdsVUhRPUq2j+MHuI4TNsBVPHRNpVQlSf8eJU6O4zB//nx+97vfceaZZ3LmmWe+qh/e0dGB53m0tLQMGW9paeGFF14Y8TUPP/wwt99+O08//fRu/YyrrrqKL3/5y68qzn0tnVA5bFoNHfkKm3rLEAAKNGRMDptWQzoha8mFEK/CsmVwwQXw5JPh41tvDYtBCDEKSSjjreL69JZsNnSXcLzta/MMrczUuqQU8RCxVnY8MpZGb9lGVRQgQFUUFCUgY2mUnfgnT3uUOBmGQbkcXSO8/v5+zjrrLL797W/T2Ni4W6+5+OKLWbx48eDjvr4+pk2btr9C3C2beyqoSsAhrTnmTc7heQGapmAqoCoBm3uk7KsQYi+0tcHnPw/f/374uKYmbGL7kY9EGpYQYt9QYVjSBOB4ARu6S7xmWl00gQmxG3RVwQcaUhaKquD7AZqq4vs+/rbjcbfHS/XOP/98rrnmGr7zne+g66+uUWtjYyOaptHW1jZkvK2tjUmTJg17/qpVq1i7di3vfOc7B8f8bev3dV1nxYoVzJ49e8hrLMvCsuK1qbXiefz66S0sWthMbdKg4vokDI3uos2vn97CnJP2rjqhEGICu/nmcFaptzd8/N//DVddBc3N0cYlhNhnVDXcG+0HHhXXx/N8dE3F1MO90tIGUsSZqirUpQxWtxfDcuQEqCgkDI2WmgTqeEyc/vGPf7B06VL+9Kc/ccghh5BOp4cc/+Uvf7nb38s0TY488kiWLl06WFLc932WLl3KBRdcMOz58+fP57nnnhsy9qUvfYn+/n6+/vWvRz6TtLsyls6CyVnuX95ORyFsOKkADWmTBZOzZKxXl5AKISagp58Ok6YjjoBbboHXvS7qiIQQ+5jrw9yWLH9duZWugjM4Xp82OOHAZmSlnogzTVGwdI3+sktnvjKwU4WGjIWlq2hVUBxtj6/Qa2trOe200/ZZAIsXL+bss8/mqKOO4uijj+amm26iUChwzrZmjO9///uZMmUKV111FYlEgoMPPnhYPMCw8TjLmgYB4VrlpK4OnjgV1yfYdlwIIXZp82ZwXRi4YXTVVXD00XDuuaDJZn4hxiNdhZfa+5nbnMH1AsquR0LX0DWFl9r7mdOcHv2bCBGRsufx1PoeckmNSTU124pDQNF2eGp9D2+e1xR1iKPa48Tpe9/73j4N4PTTT6e9vZ1LL72ULVu2cPjhh3PvvfcOFoxYv3496jibey45Hk0Zi0k5i66iQ0CAgkJ9yqA5Y1Gqgs1xQoiIOA584xtw2WVwwgnwu9+F401N8KEPRRqaEGL/8v1wqd6/NvWTr2yvypuxdOZNygzpPiBE3LiejwJ0F1z6Si5BEBZ79XxIGiquF/8TeLcTJ9/3+drXvsZvfvMbbNvmLW95C0uWLNnjEuQjueCCC0Zcmgfw4IMP7vK13x/YBF1F3CDgpa39TK61mNWUwfV8dF2lZDu8uLWfN8+TPQlCiBE88EBYLe/558PH7e3Q1we5XLRxCSHGhOsH9BRtEqZKyrBwg2DbhvuAnpKN60sXXBFfmqIyqTbBuo4i3SVnsKp0bcJgcm0CTYn/RMluJ05f/epXueyyy1i0aBHJZJKvf/3rbN26dZeNasXIbM+nMWPRXXRo9xz8IEBVFQxVoTFjYVdBxi2EGEMbNsCnPw0/+1n4uLERrr4azjkH2Q0uxMRRtF0ylsHmnjIdBTu8flAUGtMmU2qSFG139G8iRERyCR3b8UmaGrUpc/D8rbgeFccnl4j/Hv/d/sT94Q9/yK233sp9993HPffcw29/+1t+8pOfDFa1E7svaaiogKUp1KUNalMG9SkDS1NQtx0XQggg7Mk0f36YNKkqnH8+rFwZ7mWSpEmICcXUFNZ2Fig6PilTJ2MZpEydouOztrOAqcV/c72YuGzX5zXTa8lYOp2FCl3FCp2FChlL54jptdhVUN1kt1O79evXc8oppww+XrRoEYqisGnTJqZOnbpfghuvDEVhVlOaf27qozNvExCgoZBL6sxqSmNUQVURIcQYec1rYNKk8Ovmm+Hww6OOSAgREdsLSBga+YrLjotTNBWSpobtyVI9EV8V10NRfBYtaEJRVMquT9II+zj1l20qbvz3+O924uS6LolEYsiYYRg4jrOTV4id8QNY312ks+BQdn2CIEBRFBw/YH13kaOm10cdohAiKuvWhcUfrrkGdB0SCfjrX6G1NdxFK4SYsCxdpSZpYGoqRcfD8wM0VSFlaCRNDUuXWWgRX5mEgaXrLN+Sp7to43gBhqZQlzKZ1Zgik4h/VendTpyCIOADH/jAkGay5XKZj3zkI0N6Oe1JH6eJqux6vLS1wKbeMra7/e6QqSt4vk+5CjJuIcq2R3u+QsX1sXSVpoxFwpQy2HutXIbrroMrr4RSCWbOhI9/PDw2ZUqkoQkh4iGTMJhal2RDdwld254kGZrCtPpkVVx4ionLVFU2dJf5v7VddBe378erS+mYmsrrZsQ/8d/txOnss88eNva+971vnwYzUTh+QHveJm1q1CRU/CCcZnc8n/a8jSNVcUTMtfeXWb65b0jiv0bPs2ByjqZsYhevFCP6/e/hwgth1arw8QknwJveFGlI450k/qIaNWUsmrIWSUOnr+zgeD6GppJLGGQSGk0Za/RvIkRE8o7HPzf2UrC9IQsoCnY4/raDJkUX3G7a7cRpX/dvmsgUBabVJ3m5q0hXccc+DCrT6lOyGkfEWtn2hiVNALYbsHxzH1nLkAvQ3bVqFXzyk9t7MbW2wvXXw+mny7K8/UgSf1GtEqbGgsk5lm/uw9xhWZ6pKyxszcl7r4i1rqLNhp4Slq6SNLTBPk6O57Ohp0RX0Y46xFHFv+7fOFRjGWRMnaxlkDKDwc7JmqKQMXVqLJlqF/HVnq8MS5oG2G5Ae77CtPrUGEdVpT76Ufjzn8O9TIsXw5e+BNls1FGNa5L4i2rXlE2QtQyZMRVVx1AVNFWhKZugJmlsW3Gl0FO02dxbwlDjf8NQEqcI+AFMrknSU3LoKzkMVA/NJHQm1yaRlXoiziqjlAsd7fiEFgTgumBsuzly3XXwuc/BjTeGJcfFfieJvxgPEqYm56moOg0pkxPnNfGPdT2s7SwOjjdmwvGGlBlhdLtHEqcIFBwHx/PIWjopU99hxgkc16MglQpFjI1WtUmqOu3EypXhPqYFC+CGG8KxQw+FP/4x2rgmGEn8hRAiGpmERi5pMKMuybS6JEEAqqqgBAG5ZLhPL+7kCicCQaDwr019aOpAA1ydurSBpobjQRD/qUoxcTVlLEx95HPU1BXZnPxKhQJcfDEcfDDcey/87/9CZ2fUUU1YkvgLIUQ0uvI2rbkkuaQeLsAIfHw/IJfUmVKTpCsf/z1O8gkRAUNTaUybGJqCqaoYmoqlaRiasm1c/lpEfA1sTn5l8iSbk18hCODuu8MleFdfDY4Db387PP00NDREHd2EJYm/EEJEIwD+sa6TIIBcUidjGYNJ1ONrO6mGnSqyVC8CuhLwzsNbufuJDTy6untwfOHkDP955FR0pRpOHTGRyebkUaxdCx/8ICxdGj6eORNuugne9S6plhexHauSvbKPniT+Qgix/3hBgKpq/HNTLx2F7dtSGtMGC1tr8IL4X/9K4hSBmrTJ7Y+soSWXYP6kHK7nY2gaXcUKv316I4vfOi/qEIUYlWxO3gXLgscfD//7+c+HBSCSyaijEttI4i+EEGNPVVVWd+TRVYXZTalwj5OikC87rO7Io6rxX3EliVMENvdUmFKf4qn1vWzsKRMACjClNsFrpteyuacSdYhCiD0RBPC3v4WNawEmT4Yf/zjc1zRrVrSxiRFJ4i+EEGOr4vq01oS98gxNw/XDBs522gClOorzxD+1G4cC4JmXe/G8gCm1CVprLKbUJvC8gGde7qmKNZ5CiG2eew7e9Kbw609/2j7+rndJ0iSEEEJsk9RUptal6ChUWLGln5e25nlhcz8dhQpTa1Mkq2CPv8w4RUDXoGh7GJqKum2/g6ooeEpA0fbQZbWIEPHX2wtLlsDNN4PnhUvx1q+POiohhBAilixDo7fk0F906SmFe5wUQMGgt+xgGfG/AJbEKQIJXWX+pCxtfRUcL5xf0lQFS9dpyVkkpByuEPHl+/CjH8FFF8HWreHYaafB9dfDjBnRxiaEEELEVMF2WbmlH11XmFoX7nFSFKi4Lis391Ow3ahDHJUkThHQAoXW2iRrO4ts6SsPjk/KJWitTaJJHych4ut974M77gj/PG8efOMb8Na3RhuTEEIIEXMF2yNQoFD26Sls3+Nv6Cq5pEbB9qIOcVQytREBw9R4ZkMvCgFzm7PMbkoztzmLQsAzG3oxpLKTEPH1n/8J6TRccw08+6wkTUIIIcRuSBoqrueja5BO6GQsnXRCR9fA9TySRvzTEplxisCWvjJJQ6M9b7Ohp38w465LmzRktCGzUEKICPk+fPe7kEiEM00Ap54Kq1dDc3OkoQkhhBDVJJswmNWU5dkNveQr9uB4xtKZPylLNmFEGN3ukcQpAl7gs3xLH5NrkkyrS+IHoCrQW3JYvqUPL4h/OUYhxr1//APOPz/8b309vP3t0NAQLsiWpEkIIYTYIxXHY25zirLt0lt2Bq9/axIGc5tTVJz4L9WTxCkCdUmT+pTFus7ikNLjCuE+p7qkGVVoQoiODvjCF+A73wn7M2Wz8KUvQS4XdWRCCCFE1bJdn76iS2ttgqlKCscL+zj5gU9fycWugj5OkjhFoDZp8IY5Dfx9TSc9JZeBtXq1SZ3XHdBAbTL+U5VCjDueB9/6Fnzxi9DdHY6ddRZcey1MmhRtbEIIIUSVS+gaJdtla97GCxiccdIUaM5aJKqgH48kThHY1FXk2Fn1FGyXjnwF3wdVhcaMxXGzG9jUVYw6RCEmnn/9K1yaFwRw6KFwyy3whjdEHZUQY6pse7TnK1RcH0tXacpYJKRgkRBiHzB0jc6iQ77ikjS3pyD5ioumKhiSOImR5FIWv3hyHUfObEBTNYq2S8rS8TyPPzy3gdNeI71ghBgT5XJY+AHCZOmzn4WpU+GjHwVd3h7FxNLeX2b55j5sd/si8jV6ngWTczRlExFGJoQYD3pKZabVp8hv7mNLb2lwvD5tMq0+RU8p/sXR5MogAqoKuq7z3UfX0ZHfXlWkMWNy5PRa1PhXYxSiurku3HorfOUr8PDDcOCB4fg110QblxARKdvesKQJwHYDlm/uI2sZMvMkhHhVAhSe39TLwtYcadMYnNku2A7LN/XyugPqow5xVHKJHoH+kktnwUZFoT5lUpcyqE+ZqCh0FWz6S/HvnCxE1frb3+CII+DCC6G9PVySJ8QE156vDEuaBthuQHu+MsYRCSHGm6yls3Bylorrk7ddSo5LwXapuD4LJmfJWvGfz4l/hOOQr8C6ziJJI7x75wfhLBQBrO0s4ivRxifEuLRpE1x0EfzkJ+Hj+nq48kr44AejjUuIGKiMUs1qtONCCDGabEJnbksNv35mI6u3FgbHZzWn+bfDppBNxD8tiX+E45Clq9RnLPIlB11TUQFVUXA8j/qMhaXLRKAQ+9Stt8LnPgf5fNiH6bzzwqSpoSHqyISIhdE+d+RzKV6kiIeoRoWKx0MvtuO4PjMaU/g+aKqC4/o89GI7sxpSUYc4KkmcImAoCnOaUjy/KU9vySEgQEGhJmkwpymFociUkxD7VF9fmDQdcwzcfDMcdVTUEQkRK00ZizV6fsTleqau0JSxIohKjESKeIhq1V1y2dBVwvF9HD8gCMJ7mYaqsKGrRHcVbFWRxCkCqqpQcX183ydhaIOJk+/7VFwfVZXESYhXZcMG6OyEww4LH3/qUzB9OvzXfyHVVwRAb8FmTWeBgu2RNjUOaEhTk564zccTpsaCyblhF+SmrrCwNSezGTExUMQjX/boKzuDDURzCUOKeIjYC/ApOi6KomDpKn4QoCoKtuvjeC4B8V8SLIlTBMqOC75CbdrEdv3BE8fUVQiU8LgQYs9VKnDjjXDFFXDAAfDUU2AYYFnw3vdGHZ2IiZe29nP/8q30lbe/1+YSOicuaGZOczbCyKLVlE1gqqoklDHWnq/Q3l9hQ3cJx9ue4Bpamal1SdrzFabVx3+5k5iYUoZOXdqko79CwXYJtjXANTWVxqxFyoh/WhL/CMch2wsoOi6TswksS8XxAgxNpVLx6Ks42N7IlY2EELtw333wiU/AypXh49racNZp0qRIwxLx0luwhyVNAH1ll/uXb6UpbU3YROGVS8BKdjirIUvA4iNfdoYlTQCOF7Chu8TCyU5EkQkxuqyp0ZCx2NxTwvUCCMBTQMGnIWORrYLZUkmcIpAwVGpSBs9v6qO37BIEAYqiUJPQwyURhiwlEmK3rV0LixfDr34VPm5pga99Dd73vnDxtBA7WNNZGJY0Degru6zpLHD4BEycBpaAVRyfrqJN2fZImBr1KVOWgMVIxfWHJU0DHC+Q6oci1vrKDvNbMhTKLlv7y2FVaQWaswkWtGToK8c/8ZfEKQK6prK1r0IA1KUM/AA0RcH1fbb2VdA1SZyE2C3Ll4c9mcpl0LRwxmnJEqipiToyEVMF23tVx8er9nyF7oLNY2u66N1hg3ZNUueYA+plCVhMpEydlKlRHOE8TZkaKVMu60R8+UrYAHdabYIDW7I4noehaZQqDv/a1MshU2ujDnFU8i8sAhXXR9dUCmWXnpI7WByiNqkzuSYpd4yE2F3z58PrXgdBEFbLO/jgqCMSMZceZdZktOPjVX9peNIE0FtyeWxNF3ObM4AkTlFLmhoHtmRZ2dY/JHlKbRtPTtDzV1QHlQDbg4dXd5GvbH+vyVg6sxrTqMR/q4okThFwXJ+N3UUCFOrTxmA5Rs+Hjd1FHEmchBjZqlXw5S/DN74R7mFSFLjnHsjlZFme2C0HNKTJJfQRl+vlEjoHNKQjiCp6XQV7WNI0oLfk0lWwxzgiMZKBsvELJmcpOR6O62PoKklDQ1OlbLyIN11V6S3ZaAo0ZszB61/H9ekt2ehVUPU2/hGOQ6qi4AUBJcelr+TSVw7/W3JcvG0V9oQQOygW4dJL4aCD4Ec/gssu236spkaSJrHbatImJy5oJveKDvW5hM6ihc0TtjAE28oDj8TSVfk3FhMDZeM1VcHUNNKWgamFSZOUjRdxV3F9pjeksAyN3pIz+GUZGtMbUlWx4kpmnCJgGSotGYtJ2QRJU8cNfHRVpVRxCbYdF0IQLsH79a/hk5+EdevCsUWL4CMfiTQsUd3mNGdpSltSdnsHGUuntTbJpp7SkIsXS1dprU2SseRyIS6asgmylkF7vkLF9bF0laaMJUmTiD0FcL2A1poEU+uSeEGApij4foDrBVTD7Rl5J4yAFgQcN7eRZau6WNWeH6wq0lqb5LjZ9WhB/Nd4CrHfrVwJF14I994bPp42LezR9O53y91v8arVpM0JWT1vZwaWMGr14T5bz/PRNBVLV0mbE3cJY1wlTE2KdYiqkzJ1dEUhaWromornBeiaguP56IpSFcVNZGojAmnLYE1Hnp6ijWVoJAwNy9DoKdqs6ciTtoyoQxQietdcEyZNpglf/GJYQe+00yRpEmI/GFjCmDZ1dFXFMsL/ps0JvoRRCLHP6CocObOOkuOxsq2fVVvzrGjrp+R4HDWzjp2sFo6V+Kd241C/7fFyV4mMpaFpGn7goykqruexoatE/wQthysmuCAI9zKlt93ZvvJK6O+Hr34V5s6NNjYhJgBZwiiE2J/8ANZ2FEjoKnOaMnh+gK6G7XjWdBaY15yNOsRRSeIUgZ6SDSjYno/vOHgBaKqPqoChqduOCzGBLF8OH/94mDT9+tfhWEsL/Oxn0cYlxARjGRoNGYvMtr0zliH7ZoQQ+0bedlnVnmdKbQrL1HA8H1NTKdseq7bmyc8eubJnnEjiFIGkruH5Aeu7ihTs7Ztw06bKzIY0SV0+qMQE0d8Pl18ON90ErguWFZYcnz076siEmHDa+8ss39yH7W7fZxuWvs7RlE1EGJkQYjxwPZ8pdUle3Jqnr+RsK0eukEvqzG1O43pSVU+MIJM0KNkuuaROa61B4IOqQX/ZoWS7ZJKyx0mMc0EAd9wBn/kMbN4cjr3rXWHxh1mzoo1NiAmobHvDkiYA2w1YvrmPrGVI1TYhxKuSSRhs6C7T3l/B9nyCbcXRKq5H0tDIJOJ//SuJUwTyZYc3zWti2eouNvWWB0+cyTUJjp1dT77sRB2iEKMq297elcPduBHe+17429/Cx7Nnhw1tTzll/wYshNip9nxlWNI0wHYD2vMVqeImhHhVgkCh7Pgc3JqjPm3h+gGGrtLZX2Zrv00QxL/4kyROEVBQWLW1QCahc0i6BjcI0BWFiuexamuBQybXRh2iELv0qpb01NfDyy9DMhlWy/v0pyEhy4CEiNJojSeroTGlECLe8mWbE+c18fi6Llav6yYIAlRVoSVnceK8ZvLl+O/xl8QpApah0lGo0JS1SFk6rhdgair5CrT3V6QBroi1PV7S4/vwq1/BqaeCpoUJ0x13wKRJMGPG2AYvhBiRNUod4NGOCyHEaGqSBs9u7GV9ZxHHC/AJ+yJVHI+ErnH41FzUIY5K3gkjEODzhjlNbO6t8OCKdh56sYMHVmxlc2+FN8xpIjyVhIin3VnSM+ipp+ANb4D/+A+47bbt48ccI0mTEDHSlLEw9ZGXyZi6QlPGGuOIhBDjjRfAuq4iPgGWoZLQVRKGhk/Auq4i3siXFrEiM04R0BWdJ9Z1UpcymFrXENax1xTyZZcn1nVyxLS6qEMUYqd2a0lPVxd86Uvwv/8bzjgN9GYSQsRSwtRYMDk3bDbZ1BUWtuakMIQQ4lXrKznUJXVacwl8GLz+VQIoOS59pfjv8ZfEKQIVz6UuZfHMxl7a+7ev52zKmhw2pYaKF/869mLi2uWSHd+n/qc/gK8sgc7OcOz00+G662Dq1LEJUAixV5qyCbKWsXdFX4QQYhSmrlKbNnlhcz+dhe1JUkPaYP7kLGYVLAmWxCkCrhvQ1lemNmkwuSaJH4CmKhQrDm19ZdydLIMSIg6aMhZr9PyIy/UWfvVi6u/8wbYHC+Hmm+HNbx7jCIUQeythalI9rwrsdVVTISLUUmvRW3TpKDgoQAAoQEfBobfo0lIb/yXBkjhFwANMQ6Or6NDWX9nWAAyylk4uaeBFHaAQu7CrJT3Jj38U7v01XHopXHABGPHvySCEENWkvb/Msy/30p6v4Hg+hhYmTodOq5FGxSLWtvRUmNuSIV9x2Nhbhm3Xv601Cea2ZNjSUxn9m0RMEqcIJAyV7qKNFwTUp0z8IEBVVMquS3fRJiFV9UTMNWUTZHWV4i3fJOjopHjR58M7ngc2h6XGM5moQxRCiHGnbHs8tqaLVVvzODvspG/rK1NyPRbNb5GZJxFb+YrLk2u6OeKAWt6ctLA9H1NX6SlWeHJNN4dOqYk6xFFJ4hQB3/eZVpdibWeRou1um3HySZoa0+pS+L5U1RMxt2wZifPPJ/HUU6DrNJxzJtTPC49J0iSEEPvFpp7SsKQJwPECVm3Ns3BSjlnN8h4s4qk+ZdJan+ThFzvpKtqDa/XqUyZzmjPUp8yoQxyVTG1EIGGpFG2XQsWl4vrbvjwKFZei7ZKw5K9FxFRbG3zgA3DccWGp8ZoauPFGmD076siEEGLcC5fnjbwP2vFe0Q5CiJipzxh4fkBPycH1wQ3A9aGn5OD5AfWZ+C/vlxmnCFS2JdmNGRM/YNtSPQVVCccr8W+cLCYa14Vbbw33LvX2hmP//d9w1VXQ3BxtbEIIMUGo6si9tnb3uBBR2tJTZnp9is6CTXt++x7/pozF9PoUW3rKUYc4KkmcIuC4PvUpk5Lj4bsBA29zmqZQnzJxRumTI8SYa2+HL34R8nk44gi45RZ43euijkoIISaUpoxJytQo2sPLSKVMjaZM/Jc6iYnLJ+DRVR28ZnotB6k5bDfc4+T5Po+u6uC1M2ujDnFUkjhFwNJVNDWsLtJR2D691Jg2mV6X3HWfHCHGSk8P1NaGf548Gb72tfDW0Ac/CJpsPhZCiLE2KZdk4eQsz2/uH5I8pUyNha1ZJuWSEUYnxK5ZusYBjWkeeamT7tL2nqV1SZ2DWnNYevyvLSRxioAXwGOru8kmDabUhX2cVAV6Sw6Pre7m5IWTow5RTGSOA9/4Bnz5y/DLX8KiReH4Rz4SbVxCCDHBJUyNg6bUYOgKvSUXx/UxdJWapM68STmpqCdiLWPpJE2V189uwDA07G19yGzHo+J5ZKz4pyXxj3AcqrgezTmLl7tKrOssDo6nTY1p9UkqrnRyEhG5//6w/9Ly5eHjH/xge+IkhBAick3ZBFnLkAa4ouoUyw7Hz23ivn9t5eVNfYN7nKbVpTj5oBaKZSfqEEcliVMEDFUhl9Q5fFotlqHi+QG6plC2fRzfw5DNnWKsvfwyfOYz8LOfhY8bG+Gaa8IKejshneuFECIaCVNjWn0q6jCE2CNpy+DOJzfSka9Qmwwr7GmqQke+zH3/2sK5x86MOsRRSeIUgdqkyYz6NP/a1Ed/2cULAjRFIZsI13jWJmVzpxhD3/oWfOpTUCyCqsLHPgaXXw51dTt9SXt/meWb+7Dd7WVx1+h5FkzOSed6IYQQQgzTa7usbi/QXbSHXD+YukJfyaXXdnfx6niQxCkCAT6qArqmoCrh7JKmKuiagqaGx4UYM/X1YdL0+tfDzTfD4Yfv8ull2xuWNAHYbsDyzX1kLUNmnoQQQggxRLHiYbsB02qTpBPGtnY8KoWyTVfRpViJ/1YVSZwi0Fd0sXSNXELH0rXBqUpLV7A0jb5i/DNuUcXWroWXXtq+d+m00+CPf4STTw4XG4+iPV8ZljQNsN2wAaMsIRFCCCHEjixd5cBJGdr6ymzpKxEEoCoKSVPjwEmZqqgqLYlTBAxT5a8r21HV8GTxfdBU6Mh7vNxV4rUH7HyJlBB7rVwOS4pfeSWk07ByZTjbpCjwtrft9repjNJnbLTjQgghhJh4GtMWuqqwta9MeYdrhYSuMqU2SWPaijC63SOJUwTKto+mqmztL1PYYVoybWk0ZxOUbbnwFPvY734HF14Iq1eHj485Bvr6wsRpD412R6ga7hgJIYQQYmwVKy4NaYOp9Sl6i85gO56alEFD2qBYif+KK0mcIqAoYOkKJ85vJmNpVNyAhK7SX3F5sa1/d1ZLCbF7Vq2CT34yTJwAWlvh+uvh9NN3a1neSJoyFmv0/IjL9UxdoSkT/ztGQgghhBhb/bbDlr4ydSmD5ow1uFXF8X229JXpt6UcuRiBHsDpr53GQy92sLaziB+ExSEa0wanv3Ya+sjbR4TYM1u2wCGHQKkEuh5WzrvkEshmX9W3TZgaCybnhhWIMHWFha3SgFEIIYQQw5m6yobuClv7yjj+9usHQ1VoziUwq2DFiiROEWiqt3jw8Q5eas9TtL3BBmA9RY2cpfOfR0+JOkQxHkyaBGeeGRaD+J//gfnz99m3lgaMQgghhNgTpq7h+wE+AboKAaAAPgG+H2Dq8b+GkMQpAh19Dk9v6mVTTxnb2+GOvaagqr28ua85wuhE1XrxxbCJ7XXXwdy54djNN4Np7vWyvF2RBoxCCBENaUAuqlHF9jh0ag0rtyrkK95gVb20pXJgc46KLeXIxQi6yzbrO4skDJWMpRMEAYqiYHse6zuLdJftqEMU1aRQgK9+Ndy7ZNthknTPPeExS/YbCSHEeCINyEW1cn1oyBjM8NKUHR/fD1BVhYSh0pA1qIaivLFYTHjLLbcwc+ZMEokExxxzDI8//vhOn/vtb3+b448/nrq6Ourq6li0aNEunx9HuqKiqyrFik9X0aG75NJVdChWfHRVRVdi8dci4i4I4O67wyV4V10VJk1vf3tYcnwMlG2Pl7uKvLQ1z8tdRcpVcKdICCGq2WgNyOV9WMRZU9bkxbY8XQUbTVFQVNAUha6CzYtb8jRlzahDHFXkV+h33XUXixcvZsmSJTz55JMcdthhnHzyyWzdunXE5z/44IOcccYZPPDAAyxbtoxp06bx1re+lY0bN45x5HuvtdZkci6sZW/p2790VWFyzqK1Nv4njojY88/DSSfBe94DGzbAzJnhLNPvf799md5+1N5f5pGXOnjkpQ6WreoY/HN7f3m//2whhJiodqcBuRBxZXs+0xrSdOQrPLyqk7+v7ubhVZ105CtMb0hje/Gfcop8qd4NN9zAeeedxznnnAPAbbfdxu9//3u++93v8vnPf37Y83/yk58Mefyd73yHX/ziFyxdupT3v//9YxLzqxVUAk49opXHVndRsP3BqnopQ+GYWQ0EFSmrJ0bxq1/B0qXhUrzPfx4+9zlIJsfkR5dtj8fWdLFqax5nhz16bX1lSq7HovktstZeCCH2A2lALqpZyfbZ0lPg2Fn1KKjhHj1DJQh8NvcUKFVBH9NIEyfbtnniiSe4+OKLB8dUVWXRokUsW7Zst75HsVjEcRzqd9LIs1KpUKlsvwPT19f36oLeB7psDwOFmY1pNvaUsV0fU1eZUpvA3HZciCGCANrboXlb4ZDPfAY2bgz/O2vWmIayqac0LGkCcLyAVVvzLJyUY1ZzZkxjEkKIiUAakItqZrs+zbkkm3sruB54QbhFRVOhOZfEroLEP9J/YR0dHXieR0tLy5DxlpYWtmzZslvf43Of+xytra0sWrRoxONXXXUVNTU1g1/Tpk171XG/WmlT5W+rOtjcWyZtaqQtnbSpsbm3zF9XdZA25Y1P7OC55+BNb4JFi8Dd1lXbsuDWW8c8aYJwqcgrk6YBjidLRYQQYn9pyliY+shVUqUBuYi7pqyJ5wesaMvzj3VdPLm+h8fXdrGiLY/nB7LHaX+7+uqrufPOO/nVr35FIjFyJZmLL76Y3t7ewa+XX355jKMczvMVJuWSbO2r8M+NfSzf3Mc/N/axta/CpFwSz9/3paNFFerpgQsvhNe8Bv72N3jpJXjqqaijQlV3fX6OdlwIIcTeGWhA/srkSRqQi2pQcjw295apOOE2lYGviuOzubdMyYn/iqtIl+o1NjaiaRptbW1Dxtva2pg0adIuX3vddddx9dVX85e//IVDDz10p8+zLAsrbiWZ1YCesoOmKtSnzcFyjH4QjqPKHqcJzffhRz+Ciy6CgSIpp50GN9wA06dHGxvQlDFJmRrFEZaUpkyNpkz87xgJIUS1kgbkolr1llxWtxfIWCoNmRRBEHZQqTjheG/JjTrEUUU642SaJkceeSRLly4dHPN9n6VLl3Lsscfu9HXXXnstV1xxBffeey9HHXXUWIS6T3kelCouGUujNm1QkzaoSxtkLI1SxcWLf8It9peuLnjDG+ADHwiTpnnz4E9/gp//PBZJE8CkXJKFk7OkXvEhnTI1FrZmmZQbmyIVQggxUQ00IJ/TnGFafUqSJlEVAgI0VcHxIF9xKVRc8hUXxwuLpAXEf+Ig8qp6ixcv5uyzz+aoo47i6KOP5qabbqJQKAxW2Xv/+9/PlClTuOqqqwC45ppruPTSS/npT3/KzJkzB/dCZTIZMpnq2JCuKjC9Ps3ja7voyFcIAAVozFgcPbMeWek0gdXVgWFAOg1LloRL9cx4zeAkTI2DptRg6Aq9JRfH9TF0lZqkzrxJslRECCGEEMPVp0zq0ybdRRsgvP5VFFAC6lIm9al4Xe+MJPLE6fTTT6e9vZ1LL72ULVu2cPjhh3PvvfcOFoxYv349qrp9Yuyb3/wmtm3zH//xH0O+z5IlS7jsssvGMvS9pijQ0V8mYWi05JIEgY+qqOiaQkd/GUUSp4nD9+EHP4B3vxtqasKT4/bbw9LiU6ZEHd1OyVIRIYQQQuwJS1U4dlYDf17exqbe7X0fW2sSHDerAasKZg4iT5wALrjgAi644IIRjz344INDHq9du3b/B7SfVRyfihdg6AqaquD74X8VFSpeQMWJfzlGsQ/84x9w/vnhf599Fm68MRyfMyfauHbTwFIRIcT4UbY9uSFSBeTvSVQjxw/oK9scMa2Gg6fU4Hg+hqZiqtBXtnF8WaonRhCosKWvwobuIvYOZZ1NTWFqXYqgqmsdilF1dMAXvgDf+U7YnymXi6Ss+KslH9xCjC/t/WWefbl3W8uB8IKmKWNx6LQamrIjV64VY6+9v8zyzX3Y7vbrhzV6ngWTc/L3JGKtt2zTU3K2Vc9T8PxwzxMEJA2N3rIddYijksQpAqqi0l2o4AcBO/aq84OA7kIFVZHMaVzyPPjWt+CLX4Tu7nDsrLPg2mthlCqScSMf3EKML2Xb47E1XcOaW7f1lSm5Hovmt8iNkRgo296w914A2w1YvrmPrGXI35OILV3TeLmrREdh2x6nIEBVFAKgMWOia/E/dyVxioDv+0yrT5GvuOiqgh+wrcqIT8bS8X1ZqjcuffnLcMUV4Z8POwxuvjmsoFdl5INbiPFnU0+JVVvzlGyPouMN3glOGRqrtuZZOCnHrObqKMA0nrXnK8PeewfYbtiAXJZQi7jSVHA8n0LFHXIem7pCTUJHq4J5gyoIcfxRAnjdAfXUJAz6Ky75sktf2aUmYfC6A+pR4r/EU+yNj30MZsyA//kf+L//q8qkCXbvg1sIUV3a8xV6Sw6bekt05m16ig6deZtNvSV6S478u46JiuujEF6A2p5HoeLgeB6aGlbnrbhy41XEl6ooNGYtEoaGpjL4lTA0GrMWahVUR5MZpwg05Sx+/ewmTENh4aQcrh+gqwp522FFWz/Hz22MOkTxarku3HorPPUUfO974dikSfDSS6BX9z+70T6Y5YNbiOoTBAEd+QreK/75ej5h24xA7ujFgaWrBMDyzf1DmpCnTI0DW7JYutwPF/FVdnyylk5rbYKK4w82wLUMlaylU66C4mjVfQVXpfqKDrmEzvpNJV4s5cMTR4WahMnBU7L0FZ2oQxSvxt/+BhdcAM89Fz7+wAfghBPCP1d50gSM+sEsH9xCVJ+EoZI0dPIVd9ixpKGTMOTfdRzkLJ3V7fkhSRNA0fZY3Z7ntTPqIopMiNGpKmzuLaMqYe/SgSXBhYoTjlfB20z1X8VVoaLjsrmvjKkrNGcT+GzbHBcEbOktU3SGf3CJKrBpE1x0EfzkJ+Hj+nq48sqqXZK3M00ZizV6norj01W0KdseCVOjPmViGWEVLiFEdUmZBgsnZ3l+c/+Q5Clj6RzUmiVlGhFGJwb0VVwaMiYlxxtSxMPQFBqzJn0Vl5p0/JuIionJUFUa0har2vOs7ihu64ALtUmD2U0ZjCrInCRxioCua6zpKFKseKgqg1OVvg8pS0PXZWN9VXEc+MY34LLLIJ8P/zI/9CH46lehoSHq6Pa5hKlRmzL45RMbac9vLx3alDE57cgpUhhCiCqUNDWm1oVFBYq2h+P7GKpKytSYUpsiKf+uY6Hi+tQkTZKGTl/ZGSwbn0sYmLoqS6VFrJmqiut7NGVMpten8QIfTVEp2Q6u72NK4iRGohB+SHUVHIJXjDdkTeK/NU4M4ThhwYd8Ho45JqyWd9RRUUe13/QWbP6+qouaVFg9z/N8NE3F0lWWrepiel1a7niK2JM+ZEMNzCRPb0iFsxmuj6GrJA0NTVVkJjkmBpZCm7pK4wh/J7JUWsRZf8XhNdPreamtn6LjowQKuqqQSySY05KlvxL/rSqSOEXAdn3mtWTJWDq9JQffD1BVhZqkwZTaFLbcMYq/jRvDYg+aBqkUfPObsHlzuJ+pCu6YvBprOgv0lcOlPLqqom/7fT0f+souazoLHC6Jk4gx6UM2XMLUWDA5x/LNfZiahrmtn4qmKixszU3opDJOBhLckSqbmrokuCLecgmDLT0F5rZkUFWVsuORMnVcz2NzT4HXTKmJOsRRSeIUgbShkTY1sgmdmoQxuDnOJyBtqaQN+YCKrUoFbrwx7Md0/fXwkY+E429/e7RxjaHCKzYl7+lxIaIkfch2rimbIGsZMhMXYzsmuK/sgyMJrog7hYC5k2r49TMbWbW1MDg+uznNvx02BYX4V++UxCkC9VmDXEJna16hXPFxAx9dVUmYKjlLpz4rm3Bj6b774BOfgJUrw8d//OP2xGkCSY/ywTzacSGiJA1Edy1hahP6968GkuCKqqWo/OlfW9jaWyGb0Af3+G/trfCn57cw941zoo5wVON7TVFMdfY71GdM0qaGYShYuoapK6RNjYaMSWd//Nd4Tijr1sG73w1ve1uYNLW0wA9/CPfcE3VkkTigIU1uW4dv1/epOC6e76OpkEvoHNCQjjpEIXZK+pAJIUQ0espOWBzN8egvu+QrLv1ll6Ljsaa9SE85/te/MuMUAS+Av67ooOC4pE0DPwDVh66uIh39NrMas1GHKAb86Efw4Q9DqRTuZ/rEJ2DJEqiJ/zrc/aUmbfK62fUjVtVbtKBFCkOIWBvYPG+7/ohVySb65vregs2azgIF2yNtahzQIMVe4kb26IlqVXI8XN/HUBUShkYQgKqA6/m4vk/Jif9Sf0mcIuB4Psu39OP7AYoyUMY+7OOkqgrOK1u3i+gsXAjlctjA9uab4eCDo44ocmXbo6focMKBTbTnKxQqLmlLpylj0b1DXych4qgpY/GM28OqrflX9MEpM7s5M6E317+0tZ/7l28dLP4C4SzyiQuamdMsN/TiQPboiWqWMTUaMxbNOYtcwsD1AwxNobfksLWvQqYKzl1JnCLg+j5pU6O75LJ9H1z4hzpTw/UlcYrMqlXw6KNw1lnh4yOPhMcfD/+rSKF42L5HZGVb/2D3+s6CQ0fe5sCW7ITfIyLiL2NqGJqK422/u2loKhkr/h/a+0tvwR6WNEFYKfP+5VtpSlsy8xQDskdPVLOWjMVJC1q47/kt/GNtz+D4tLoEJy+cREsV3LiSxCkClqEytT5J0FUadmdvan0Sy5jYS0UiUSzC1VfDtdeGnYiPPhrmzQuPjeOeTHujZHtDkqYBxW3j0+VDW8RYe76C58OCydlh/Yo8jwl74bljm4FXkjYD8SF79EQ1C4BCxUFBIWWqg8UhFBQKtlMFNfUkcYpEjWXSmDapS5qkLB3H9zE1jULZQVPD42KMBEFY5OFTnwqLQAAsWgS6/NPYmaLtDkuath/zKNojX3wJEQcV1ycg7Du2Y7+igRXSE/XCU9oMVIfR9uBN9D16It629Fe4959tzG7OMKspjesH6KpCvuxy73NtHDm9PuoQRyVXhxFQfHjDnEb+trKDdR0FvCDs49ScsXjDnEaUifm5PfZWrgyLPdx3X/h42rSwR9O73y3L8nbB0lUMTRmyP2SAoSnywS1iTS48RyZtBqqDNMAV1SxvuwQKrOrIoygKA7v8gyAgUMLjcSeJUwQqnsvGnhI1KZO6tIXthX0YPD9gY0+JKTmpirPfFYtw7LHQ1QWmCZ/9LFx8MaSllPZoMgmDqXVJNnSXXrG5XmFafZJMQvqQifiSC8+RDbQZGGm5XlRtBsq2J72KXkEa4IpqlkvoWLpKf8XF9YOBvAldVchaOrlE/NOS+Ec4Lqms7yqxoq2f/rIbliNXIJvQmdeS5ejpDVEHOD4NLKYFSKXgoovgr3+Fr38d5s6NNrYq0pSxaMpaJA19WDnnTEKbsBeeojrIhefIatImJy5oHrGq3qKFzWNeGEJKbu9cUzaBqapSNl5UneaMxQFNGVZvzaNuqyqtouAFAQc0ZWiugusHSZwiUHBd1nYUmN2YJpPUcTywNIW+ksPajgIFN/5TlVXn+efDZXlf/CK8+c3h2Gc/GyZPsixvj+x44WnusKxpol94iurRlE2QtQyZzXiFOc1ZahIGK7b00VfxyFka8yblaBrjVRBScnvXXplUlmyPvrIjSaWIve7+Cu88ZBJ/eb6Nzf0V/CBAUxQmZS1OWthCd38l6hBHJYlTBHwfDp1Wy9MbumlbF54kigLNOYvDp9Uh1cj3of5++PKXw1kl14WeHvjHP8L/4erE3MuwL8iFp6h2CVObkNXzdqW9v8zyLeEFuamplN2A5Vv6QGFML8il5PbODSSVnh9ge2FVSFNX0VRNkkoRe4qu8q/1XTSkLRqzCWzPw9Q0Aj/gn5t7OW5WY9QhjkoSpwjkkjovtuVZ31lixwJO5c4SacPg5IUt0QU3XgQB/PSn4azS5s3h2LveBTfdJDNM+4hceAoxfgxckOfL3rAluGN9QS4lt3dupD56AClTkz56IvY0ReXZl/vY3FciCMKiEIqioCgBk3NJjp/dHHWIo5LEKQIlx6O35GCo6pBmt4aq0ltyKDlS9vVVee45OP98eOih8PGcOeGM0ymnRBuXEELEVHu+Qnt/ZYSiL2Wm1iXH9IJcKh/uXMn2eLGtn4rr4fo+nuejayoVF16UPnoi5kq2S1fRxnZ9VDXs46QS4Hk+XUWbklTVEyMpVDw8P6A5Z2HqKr4frhqzXR/XCyhUJHF6VZ5/Pkyakkn40pfg058GK/4bDoUQIir5sjMsaQJwvIAN3SUWTnbGLBapfLhzRdulYHts6ikNmXmzdJXW2qT00ROxVvF8apIGZdcjX/YGq+plEho1SYOKF//ZZEmcImBoKtMbUqzvKrC1uzJ44tSnDWY0pDG0iXs3ba/4PqxZA7Nnh4/f856wR9PZZ8P06dHGJoQQVaDi+iP2ZoMweRrL5XFS+XDnNEWhrbc07O+j4vq09ZbQZCm6iLGMpVEoe7RkEsyo1/F8H01TKVdcCmWPjBX/f9uSOEWgtdbCcV1mN6Q5YrqF6wUYukJPvkLRcWmtnbh30/bYk0/CBRfASy/BihVQVxfuYbrkkqgjE0KIqpEydVKmNmTfzPZjGilzbC8XpADNyLwgIJs0qHgVdrw5r6mQSxl4wcjJrxBxoKHwpgVN3L98K8vb8oPjU2sTnLigGY34J/6SOEWgUvFYtHAy9zy9kYdWdQ1MODFvUoZTD59CRZbqja6rK1yGd9ttYSGIdDpMot7ylqgjE0KIqpPcVlxgZ0UHkhEkLFKAZriUqdOYsTA1laITLvvXVIWUoZFLGmOe4AqxJ9JJnf6iw4JJWQ6ZUoMb+BiqhuN69Jcc0sn4n7/xj3AcKjoeD7zQRkJXOWpmLa4PugqO6/PAC21MOVqWl+2U78Ptt8PFF0NnZzh2xhnwta/BlCnRxiaEEFVqYF/RwVOy9BRdyrZL0tSpSenAxN5XFCc7Jrj6Dsv6o0xwhdhd3UWbouOxubdE0fbxA1AVSJkqU9QU3UU76hBHJYlTBEpewNrO4raKeioBAQoK4KOrKqWdrDOf8CoVOOEEeOyx8PFBB8HNN8Ob3hRpWEIIUe0SpkZrbZL7l2+lr7y9wEAuofOWBc0TfolcXAwkuAsmZyk5YR8nQ1dJGhqaKgmuiDfbhZVt/fQUnbCq3rbr3+6iT8H2eMv8+LfjkcQpAkrgY6gqCyZnqUtZ2J6Ppal0FSu81FZACeJfVSQSlgULF8Ly5WFT2/PPB8OIOiohhKh65W2V2qbWpYb1cdrYU2JKbUqSpxjYsXCGqWmYWvh3oqlSOEPEn6qElaVrkgaaquLjoyoqnudTrHio8d/iJIlTFCxN4+2HTGbpii08uLJzcHxWU5K3HzIZS5M3PgA8D771LXjrW7dXzLv2WrjySpg0KdrYhBBiHBlorGrqKo2vmLWw3UAaq8ZIUzaBqaqs6SxQsD3SpsYBDWlq0mbUoQmxS0lTZW5zhhVteUpOZfu4oTOvJUPSjH9VaUmcIlCfNXliWSdtvRVqk/pgOfK23gpPrO3khAMbog4xesuWhTNKTz0F73wn/OY34XhjY7RxCSHGhbLtScW2HYxWbnwsy5GLXWvvLw8p1V6yPfrKDgsm52jKJiKOToidM1SVTMJAIaBgb39PSRkBmYSBoUriJEbQ1ltB1VTqUiaFbc3qFBXqLBNVV2nrrYzyHcaxtjb43OfgBz8IH9fWhjNOQRCWGRdCiFfplReewLZ9IxP3wtPSd33BMtpxMTbKtjfs3IVwVnD55j6yljGhbwCIeKu4Pi+29dFSm2BWUwbXD9BVhYLj8mJbHxU3/quJJHGKQMF26S7Y1CQNGjNW2ABMVXE8n+68PZhMTSiuC7feCpdeCr294dh//zdcdRU0N0cbmxBi3Bi48PT8ANsLN9ebuoqmahP6wnOg6EC+7A3b45RJaFJ0ICYGllSORJZUirjrLTs01yTIlxy6iw5+EJbTN1RorknQW3aiDnFUkjhFIJvUcbwA23UwdHXbZIqP43ooikK2CurY73P/+79w4YXhn488Em65BY45JtqYhBDjzsCF5876FU3UC8+dV9VzpKpejMiSSrG34rA82dI1UoaG5wYYejC4mEhXwl5klh7/95kJeIUevYaUxezmFE+t76XQ5w2WY0xbGq+ZXkNDaoLc2dtx+d2558IPfxj+99xzQQpkCCH2g5LtDUuaAIrbxqdPwKQJtlfVm9uSGVbmWqrqxYcsqRR7Iy7Lk1uyFj0ll+Wb+lDU7ZeBgQ8LWnO0ZON//SuJUwR6CxXmNuVo77fp6K8QACoKDVmTuU05egvjfI+T48DXvx4WfLj/ftB1SCTg73+XfUxCiP2qaLvDkqbtxzyKE3GpNEOXgO1Y5trzwfNlCVhcDCypHGm5nqlLHycxXJz2xeVLLgc0pGnrK7GxZ/u17pRaiwMa0+RL8X//lcQpAhUf/rWpm8Om1GDqKrbrY+oatuvxr03dHNiSiTrE/WfpUvj4x8NeTAB33w1nnBH+WZImIcR+ZukqSUthai5F3nYpVFwylk7a1NnQV5ywd+xlCVh1GOjjtKajjw3dFfIll2xSZ0qdxawm6eMkhovTvrjeisOqrX2cMLcRH4Wy45E0NBQCnt/Ux1HTa8ckjldDEqcIWJpKbTrBo6s76Sk5EIRV9WoSBgtba7C0cfjB/fLL8OlPh4kSQFMTXHMNnH56tHEJISaUTMJgVkOanz72Mivb8gz0gziwJcN7j5lGJjExm2rLErDqsbajwE+WbWB1ZwE/CFAVhVkNad537AwaMxOzKqTYuTjdFNEUhdktGV7aWqDgePg+aCqkDI3ZLRm0KriBLolTBExdZVN3ma39lSF17CuOT21PGXM8fUC5Lnzta/CVr0CxCKoKH/sYXH451NVFHZ0QYqIJfH7+xAZe2prHD4JtaVPAS1vz/PyJDRzcWhN1hJGQJWDVYXN3kR//fR0be8tDNtJv7C3z47+vY2ptksl1sqRSbBenmyJTahPkV3hs6ivjeT5+AKqi0KMp1KVNptTGP/GXxCkCRcels1DB1FUsQyMIAhRFIQgCOvMVik7813juNk2D3/8+TJre8Aa4+WY47LCooxJCTFDPb+5nfVcJVVWGfACqqsL6rhLPb+5nWsM4Xi69EwNLwF65F8LUFRa2yhKwuPjXpl429pRHPLaxp8y/NvVK4iSGiNNNkYLtUZM0mFqboux422ZMVRKGSk3SoLCT/adxIolTBIq2T0uNhdIHhYqHr4TFIdIJneacRdGu8rXka9dCfT3kcuG+pVtugWefhfe9T/YxCSEi1V20IQjLj3s+gzeuNBUIth2foJqyCbKWEXnJYrFzveVdX1iOdlxMPHG6KdJbCns3qWqArinbZpxAVQP8IKC3JH2cxAhyCYP+koPnB2QS+mA5Rtfz6S855Kp1jX25DNdeGzatveCCcIkehDNMMsskhIiBrKUTAGz7wB64mRME249PZAlTk+p5MVaT2PVF7mjHxcQUl5siCUPjyZe7aesdXj16S1+ZE+Y2jWk8e2Nif0JEJGGpNGQSbO7rpX+H0ovZpM7MhjQJqwr3OP3ud2ED29Wrw8fPPAO+H+5pEkKImJjTnGFGQ4p1ncVhx2Y0pJjTPPGW6e0oDk0yxc4d1FrDlNrEiMv1ptQmOGiC7tETo4vDTRGPgLLt4/vgh7ewUFBQgLLt4zFy9b84kavaCJTKLrmEzpSaBDMbU8xoSDGzMcWUmgS5hE6pXEV7nFatgv/3/+Cd7wyTptZWuOMOuO8+SZqEELEzoyHDGcfMYEZD6hXjKd57zAxmTMD9TQPa+8s8vraTFVv6WdtRYMWWfh5f20l7/8h7asTYm1yX4n2vmzFsE/2U2gTvP26G7G8SsVaxPVpyCSxDpeIGVNyAsutjGSotuQQV2eMkRlJyPFR83n/cdIp2QL7ikrV0kqbCQys6KDnxP3EA+OUv4b3vhUoFDAM+9Sm45BLITNwLDyFEvCVMjcOm1pC1ZrCus0K+4pCxDGY0WMxurpmwsytxapIpdu21BzQwtTbJvzb10lv2qEloHNRaI0mTiD3LUOksVJhWn2SuoeH6oKtQdjw6CxUsI/433CVxikCjafCWhZO44/GXWbk1P7jH6cDmDGccPY0atUo+nF73ujBheuMb4RvfgPnzo45ICCFG1VtyeHZjns68jef5aJpNb9mhIZOasH1w4tQkU4xO11QShobthzcD9PHY/1GMO0lV5TXT6mjvr6AqCpoaoKsKhqoyqzFDsgpWKkniFIGGWp1b/riWF7b0YWx7s1OAf23u48ePvcylb58TbYA7s3JlOMv0+c+Hj1tb4emnYdYsqZY3AcleCFGNegs2DyzfCgSYmkrJ98Om437AA8u30pS2qEmbUYc55uLUJFPs2rMbuvnlExtpz2+vANmUMXn3kVM4dKr0RxTxlTA1Xj+nkZ/+fR3Pt/UP9B9nYUuW179mSlVcQ0jiFIGXOips7C4S+NBrb9/PlNRVNnYXeamjwuEHRBjgK+Xz8NWvwvXXg+PAkUfCSSeFx2bPjjY2EYn2/vKwZT1r9DwLJudoyk7MO/aiOqzpLOD6Pn9d0c6G3vJgOfKpNQlOmNfEms4Ch0/AxClOTTLFzrX3lYclTQDteZtfPrGRybkkTTl5DxYxpaj8eNlaUgmdRQua8bywLHlnwebHy9by6ZPmRR3hqCRxikB/xaGn5KCrCtmEPphx+75PT8mhvxKTOvZBAHffDZ/+NGzYEI6dcgocEKesTow12Qshqlm+bPPXFe280NaP4/k7jIfvu4dMyUUVWqQGmmR6fkDJ8XBcH1MPl4Np6tg2yRQ7t2JL37CkaUB73mbFlj5JnERsbe6v0J630YoOW3orBEHYfNxxPTw/YHP/8DLlcSOJUwSyloGuKpQcHz/Y/sGtKpA0VLJWDPo4Pf88fPzjcP/94eMDDoCvfz2soCfL8iY02QshqllXwRmWNAE4ns8Lbf10FWJy42qMJUyN1tok9y/fSt8OlV1zCZ23LGiWmyEx0VcJi0d5vk/F9cNmooqCpatoqjp4XIg4sh2XXFKnI29TzNsD8wakLI3GjIntxL+qtCROEZhcazGrIc1zm/uHjPsBzGpIM7k24jt7ngfveldYajyRCPc0XXQRJJPRxiViQfZCiGpWdl0sQx2WOEFY8ansxv+De38o2x6bekpMrUvRV3ZwPB9DU8klDDb2lJhSm5LkKQZylkbF9egrOfg73L8qKJBLGuQs+TsS8VWXsugpOnQXHHZ8B664PrqqUJeK/8y2JE4R6OiucNqRU2l+qZ2OfPjmp6kKDWmd4+c00dEdwVRlELBtzhQ0Da65Bn70I7jxRlmaJ4aQvRCimpmaTmtNkk2UyO8ws5JJ6EypSWJqE/NjcWAm2dRVGl+xLE9mkuNjdlOGtKnRUxw6M+oHkDY1ZjdJOxARX2lLoyljUbR9VHXbZacCnh8uF05XQeI/MT8hIuap8Mz6Lg5sydCScyk7PglDpSap88z6Lo4/sHlsA3r2WbjgAjjrLDjvvHDstNPCLyFeYWAvxEjL9Uxd9kKIeJtZnyJpaDSmLSbnkoNLnRzPJ2FozJygyYHMJFcHN4B3HjaFe57eyLrOwuD5O6MhzTsPm8JOVlELEQud/WWOP7CR+Xkbzw9wPB9TU1FVheaMSWcVNNuWxCkCaVMnkzL5/bNtbOotAaCgMLkmwQnzGkmbY/TX0tMDS5bALbeEy/PWrYNzzgFdTguxcwlTY8Hk3LACEaausLA1J8t5RKwd0JTh3UdM4edPbmRdR2FwfEZjmv84cioHTNA79gMzxbbrD1uqZ+qqzCTHRMX1yZds3jyvkUKljqLjkTI00pZGvmRLgitizdI1Ko5HW0+ZrqKN7weoqkJ9yiRnaVh6/K8f5Ao5ApoGj6/pwvF9ptalBu8YVVyPx9d0ccLcxv0bgO/DD38In/scbN0ajv3Hf4TlxiVpEruhKZsgaxnSx0lUnZq0yeHT69BVla6iTaHikrZ06lMmh06rmZA9nCCcSX7G7WHV1jyOt/2GiKGVmd2ckZnkmFCBdd2lIX9H+bIH/WBoCodOkz5OIr6ySYPnt+T518Ze7G37TBVgvabiBAHHz2mKNsDdIFfJEejM2xiaiqGqVFwP3w+3FhmqiqGpdO6k1Og+8c9/woc+BMuWhY/nz4dvfGN7XyYhdlPC1GTPg6hKc5qzNKUt1nQWKNgeaVPjgIb0hE2aBmRMDUNTcbztldkMTSVTBfsOJgpVZdsMYLg/xPF9DFVFUcLOJqpMDIoY6y27dBdsNFWBbW8zAQqaqtBTsOktx784jyROEQgChbLj0VNyqLjbP6AsXcPUFYJgP5b7LpXg73+HdDpcpnfhhWBO7IsFIcTEU5M2J2Sj251pz1fwfFgwOTvYx8nQVZKGhuchxSFiwvVhbnOWv67cOqR0fn3a4IQDm5GVeiLO8hWHzkIFTYWapEEQhB1uPN+no1AhH5c+prsgiVMEckmDsuNTcT3UbbeJFAUqrkfZ8ckl92EfJ9+HJ5+Eo44KH7/2tfDtb8Pb3gZTpuy7nyOEEKJqVVyfgLC6lalpmFo4yzRQtV32zsSDrsKLbf3Up03Slo7n+WhauAftxbZ+5jSnow5RiJ1K6Bol28P1A1T8wT5OPgG6qpCogj1OMqkbAd/zOXhKjmzCoOT4lFyfouOTTRgcPCWHP0J/kb3yj3/A614Hr389vPji9vFzz5WkSQghxCBpM1AdfB9sz8fzQVdVLENHV1W8beO+5LcixtLbikvVJg1ySZ2apE5N0qA2abBgco50FeyTlhmnCJQ9HwV4zdQaFEXB9QMMVQmLRGw7/qp0dMDFF8Ptt4eLoHM5eP55mDt3X4QvhBBinJE2A9XBB6bWJdnwigIRhqYwrT6J5E0izpQA3jK/mfv+uYW1XcVwDJhRn+ItC5pRqqCcviROEUjoKgoB2aSBqak4vo+pqlQ8n7LtkNjbO3ueB//7v/ClL0F3dzj2/veHzWwnTdp3v4AQQlS5su1JVcgdSJuB6mDpKjVJk6ShS9l4UXVMQ+PFtl7eeGATb9FUSo5H0tRwXJ+X2nqZ15SNOsRRSeIUgbSh0VqXZMWWAmXXw/XDdcsJXWPepAxpYy8+oIIA3vQmePjh8PFhh4X9mV7/+n0auxBCVLv2/vKwBGGNnmfB5BxN2USEkUVL2gzE38DMIKg0vmIWUGYGRdwVbYfpDRmWb+qn5Hh4foCuqSR0lQWtWYq2FIcQI3D9gP6yx7rOIh2FymBVkca0RWttAtffi7lKRYG3vz0sN/6Vr8CHPyw9mYQQ4hXKtjcsaQKw3YDlm/vIWsaEThSkzUC8ycygqGaGprG+q8TzW/roLthhcQgF6lIm6YTOgpZc1CGOSq6sI2AHAY+81EEA1KdNPD9AU1W8wOeRlzp449zdaADmuuGM0hFHwPHHh2Of/jScdx40xb+BmKh+stRJVKP2fAXbDbBdf9hSJ1Cl7LaIvaZsAlNVpQ+ZqDqO7/PE2m50VWV2cxY/AE1V6C3aPLG2mxPnxf/6VRKnCPSWHFQl/IAuOdu3ciaN8OKztzTKVOXf/gbnnx/OLh18MDz1VDi7ZFmSNIkxIUudRLWquD69JXuEzfVlptYlpey2iL1Xvv+WbI++siPvvyL2ChWPlhqLl9qLrOksDo7Xp03mNKUoVLxdvDoeJHGKgKWpFG2XhrRByjQIggBVVShUHIq2i6XtZHPnpk3w2c/CT38aPq6vh49/PJznFGKMyFInUc1UGJY0AThewIbuEq+ZVhdNYELsBnn/FdVM1xQ6+ivkXzFBkC85dPRX0LX4X89K4hQBS1c5amYtjhvgAa4XYGgqKgmMkari2DZ84xvw5S9DPh8mSh/+cLiXqaEhkt9BTFzt+QqOG6CpUHI8HNfH1FUShobjBrLUScSaqoKhqTje8DubhqaiSlEyEWMDS01HYsv7r4g5S1Mp2B6zm1OkTAMvCNBUhWLFoavg7HziIEYkcYpARld5/ZwG2vsqFOyAsuORNDRSpkJTLkHmlYnT738fzjQBHHNMuLfpyCPHPnAhCJc6BcDyzf0U7e0XnylT48CWrCx1ErHm+nBgS5aXtvbTU3LwPB9dU6lJGsxpziKnr4izihv2gVRHuHHl+8j7r4g1BThxXhMlJ9xb6vg+pqZiuz5JQyX+802SOEVC1VRqdB01p9LWbwOQtnSasyZZXUXVVHAcMIzwBaeeCv/xH2HVvA98ALklKqKkq7CybWjSBFC0PVa29TOnOR1RZEKMztLDD+ekoREE4WZlQ1VJGhrKtuNCxJWlq7u8cSXnr4izTFJlcm2Sx9d001W08f1wxqkuZXLMAXVkkvE/fyVxioCuK/TaLs9u6KOr5OB64R2jTd0GhzdbHHbnt+CeO+HJJ6GmJlyad/fdUYctBAC+D4438l1Nx/Px5YaniLGcpbO6PY8XDF3uVHI8VrfnOWqG7HES8TVw/o5042p1e57XyvkrYkxTNVZu6SNtqtSnMzjbrn/LtsuKLX28Znpt1CGOKhap3S233MLMmTNJJBIcc8wxPP7447t8/t133838+fNJJBIccsgh/OEPfxijSPcNn4AX2/MkLYMDGtNMa0gzsyHNIf96jJPPfDszbrgSVq+G730v6lCFGMYHptYlMV6xidPQFKbVJ5G8ScRZX8WlOWexvqvIPzf1sWJLnn9u6mN9V5HmGou+iht1iELsVF/FpSFjjvj+25g15fwVsdbVb1OXsdjYU+axNZ08sa6bv6/uYmNPmbqMRde2VVhxFvmM01133cXixYu57bbbOOaYY7jppps4+eSTWbFiBc3NzcOe/+ijj3LGGWdw1VVX8f/+3//jpz/9KaeeeipPPvkkBx98cAS/wZ4rFD1qkyZ/+OcWXmovMrW3jUuWfpuTX/w7AJWGJqwbr4f3vS/iSIUYztJVapImSUMf1gfHHKm4iRAxUrI9NvaUySUMdE3d1kdPIWVobOwus2BS/Mvhiomr4vq7fP+VPU4izhQVnnu5lzWdhSHtePIVB11VOLoKZkwjv8K54YYbOO+88zjnnHNYuHAht912G6lUiu9+97sjPv/rX/86b3vb2/jsZz/LggULuOKKKzjiiCO4+eabxzjyV0FTwqRpa4GPP3IHf/nORzn5xb/jKip3v/E/eei3D8FZZ0mZcRFLTRkLU1cwdZXGjMXkmiSNGQtTVzF1haaMFXWIQuxU0XYp2h76tovNupQ5mEQVbY+iLXfsRXwN3Jga6f13x+NCxJHtBaxoy1OwffyAwa+C7bOiLY/tjVwxMk4i/Rdm2zZPPPEEixYtGhxTVZVFixaxbNmyEV+zbNmyIc8HOPnkk3f6/EqlQl9f35CvqPWUXV5qL4KiMLNnMwnXZtn0Q3j7Of/DZ489m049GXWIQuxUwtRYMDmHqQ9N7E1dYWFrTnqIiFizdHXYMqcBhqbIhaeItYEbVyORG1ci7mzPxzRGfo81DRV7J/un4yTSpXodHR14nkdLS8uQ8ZaWFl544YURX7Nly5YRn79ly5YRn3/VVVfx5S9/ed8EvI9UHI+MqZG3Pa4+4RwePOBIfrvgjaAoZEyNiiNLRUS8NWUTZC2D9nyFiutj6SpNGUuSJhF7mYTB1LrksCa4A3v0MgkjwuiE2LWBG1evbIIrN65ENdBUldaaJFCit7R9dr8mqdNak0SrgqrRke9x2t8uvvhiFi9ePPi4r6+PadOmRRgR5BI6TRmTIF+hM1vH7w86ARVIGipNWYtcYtz/tYhxIGFq0mhRVJ2mjEVT1hpxj0gmockdexF7cuNKVKvGtEnKVKlLGrRkLXw/7LBjuz4pU6UxbUYd4qgivUJvbGxE0zTa2tqGjLe1tTFp0qQRXzNp0qQ9er5lWVhWvD4IZzWmOaApRcX3qQkg8MMNcygwqzHJrEbpgyOEEPvDjnfszR2W5ckde1FN5MaVqEaNGZNFC1r4w3Ob2dBTggBQYGptkpMWttCYkcRpl0zT5Mgjj2Tp0qWceuqpAPi+z9KlS7ngggtGfM2xxx7L0qVL+eQnPzk49uc//5ljjz12DCLeNw6dXs97X3cAP3hkDWs6iwRKgKIoHNCQ4ozXHcCh0+ujDlEIIcYtuWMvhBBj79Dp9XQWHMqOR9HxqDg+lqGSMjQWtOSq4vo38jVhixcv5uyzz+aoo47i6KOP5qabbqJQKHDOOecA8P73v58pU6Zw1VVXAXDhhRdywgkncP311/OOd7yDO++8k//7v//jW9/6VpS/xh5btKCF5rTByrY8fRWHnGVwYEumKk4aIYSodnLHXgghxt6bF7TQUMXXv5EnTqeffjrt7e1ceumlbNmyhcMPP5x77713sADE+vXrUXfYLHbcccfx05/+lC996Ut84QtfYO7cudxzzz1V08NpR4dOr6+aE0UIIYQQQohXq5qvf5UgCOJfNH0f6uvro6amht7eXnK5XNThCCGEEEIIISKyJ7lB/Ov+CSGEEEIIIUTEJHESQgghhBBCiFFI4iSEEEIIIYQQo5DESQghhBBCCCFGIYmTEEIIIYQQQoxCEichhBBCCCGEGIUkTkIIIYQQQggxCkmchBBCCCGEEGIUkjgJIYQQQgghxCgkcRJCCCGEEEKIUUjiJIQQQgghhBCjkMRJCCGEEEIIIUYhiZMQQgghhBBCjEKPOoCxFgQBAH19fRFHIoQQQgghhIjSQE4wkCPsyoRLnPr7+wGYNm1axJEIIYQQQggh4qC/v5+amppdPkcJdie9Gkd832fTpk1ks1kURYk6HPr6+pg2bRovv/wyuVwu6nBEzMn5IvaUnDNiT8k5I/aUnDNiT8XpnAmCgP7+flpbW1HVXe9imnAzTqqqMnXq1KjDGCaXy0V+4ojqIeeL2FNyzog9JeeM2FNyzog9FZdzZrSZpgFSHEIIIYQQQgghRiGJkxBCCCGEEEKMQhKniFmWxZIlS7AsK+pQRBWQ80XsKTlnxJ6Sc0bsKTlnxJ6q1nNmwhWHEEIIIYQQQog9JTNOQgghhBBCCDEKSZyEEEIIIYQQYhSSOAkhhBBCCCHEKCRxEkIIIYQQQohRSOK0n91yyy3MnDmTRCLBMcccw+OPP77L5999993Mnz+fRCLBIYccwh/+8IcxilTExZ6cM9/+9rc5/vjjqauro66ujkWLFo16jonxZ0/fZwbceeedKIrCqaeeun8DFLGzp+dMT08P559/PpMnT8ayLA488ED5fJpg9vScuemmm5g3bx7JZJJp06bxqU99inK5PEbRiqj97W9/453vfCetra0oisI999wz6msefPBBjjjiCCzLYs6cOXz/+9/f73HuKUmc9qO77rqLxYsXs2TJEp588kkOO+wwTj75ZLZu3Tri8x999FHOOOMMzj33XJ566ilOPfVUTj31VP75z3+OceQiKnt6zjz44IOcccYZPPDAAyxbtoxp06bx1re+lY0bN45x5CIqe3rODFi7di2f+cxnOP7448coUhEXe3rO2LbNSSedxNq1a/n5z3/OihUr+Pa3v82UKVPGOHIRlT09Z37605/y+c9/niVLlrB8+XJuv/127rrrLr7whS+MceQiKoVCgcMOO4xbbrllt56/Zs0a3vGOd/DmN7+Zp59+mk9+8pN88IMf5L777tvPke6hQOw3Rx99dHD++ecPPvY8L2htbQ2uuuqqEZ//nve8J3jHO94xZOyYY44JPvzhD+/XOEV87Ok580qu6wbZbDb4wQ9+sL9CFDGzN+eM67rBcccdF3znO98Jzj777ODf/u3fxiBSERd7es5885vfDGbNmhXYtj1WIYqY2dNz5vzzzw9OPPHEIWOLFy8OXv/61+/XOEU8AcGvfvWrXT7noosuCg466KAhY6effnpw8skn78fI9pzMOO0ntm3zxBNPsGjRosExVVVZtGgRy5YtG/E1y5YtG/J8gJNPPnmnzxfjy96cM69ULBZxHIf6+vr9FaaIkb09Zy6//HKam5s599xzxyJMESN7c8785je/4dhjj+X888+npaWFgw8+mCuvvBLP88YqbBGhvTlnjjvuOJ544onB5XyrV6/mD3/4A6eccsqYxCyqT7VcA+tRBzBedXR04HkeLS0tQ8ZbWlp44YUXRnzNli1bRnz+li1b9lucIj725px5pc997nO0trYOe/MR49PenDMPP/wwt99+O08//fQYRCjiZm/OmdWrV3P//fdz5pln8oc//IGXXnqJj33sYziOw5IlS8YibBGhvTln3vve99LR0cEb3vAGgiDAdV0+8pGPyFI9sVM7uwbu6+ujVCqRTCYjimwomXESYpy4+uqrufPOO/nVr35FIpGIOhwRQ/39/Zx11ll8+9vfprGxMepwRJXwfZ/m5ma+9a1vceSRR3L66afzxS9+kdtuuy3q0ERMPfjgg1x55ZXceuutPPnkk/zyl7/k97//PVdccUXUoQnxqsiM037S2NiIpmm0tbUNGW9ra2PSpEkjvmbSpEl79HwxvuzNOTPguuuu4+qrr+Yvf/kLhx566P4MU8TInp4zq1atYu3atbzzne8cHPN9HwBd11mxYgWzZ8/ev0GLSO3N+8zkyZMxDANN0wbHFixYwJYtW7BtG9M092vMIlp7c85ccsklnHXWWXzwgx8E4JBDDqFQKPChD32IL37xi6iq3LcXQ+3sGjiXy8Vmtglkxmm/MU2TI488kqVLlw6O+b7P0qVLOfbYY0d8zbHHHjvk+QB//vOfd/p8Mb7szTkDcO2113LFFVdw7733ctRRR41FqCIm9vScmT9/Ps899xxPP/304Ne73vWuwSpG06ZNG8vwRQT25n3m9a9/PS+99NJgkg2wcuVKJk+eLEnTBLA350yxWByWHA0k3kEQ7L9gRdWqmmvgqKtTjGd33nlnYFlW8P3vfz94/vnngw996ENBbW1tsGXLliAIguCss84KPv/5zw8+/5FHHgl0XQ+uu+66YPny5cGSJUsCwzCC5557LqpfQYyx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\n",
      "text/plain": [
       "<Figure size 1000x600 with 1 Axes>"
      ]
     },
     "metadata": {},
     "output_type": "display_data"
    }
   ],
   "source": [
    "# 1. \n",
    "y_pred = model.predict(X_test)\n",
    "\n",
    "# 2. \n",
    "import matplotlib.pyplot as plt\n",
    "import seaborn as sns\n",
    "\n",
    "plt.figure(figsize=(10, 6))\n",
    "sns.scatterplot(x=y_test, y=y_pred, alpha=0.3)\n",
    "plt.plot([0, 1], [0, 1], color='red', linestyle='--') \n",
    "plt.title('Actual vs Predicted Student Performance')\n",
    "plt.xlabel('Actual Score')\n",
    "plt.ylabel('Predicted Score')\n",
    "plt.show()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 20,
   "id": "6afd9247",
   "metadata": {
    "execution": {
     "iopub.execute_input": "2026-04-24T22:33:27.720266Z",
     "iopub.status.busy": "2026-04-24T22:33:27.719399Z",
     "iopub.status.idle": "2026-04-24T22:33:27.766734Z",
     "shell.execute_reply": "2026-04-24T22:33:27.765721Z"
    },
    "papermill": {
     "duration": 0.059245,
     "end_time": "2026-04-24T22:33:27.768665+00:00",
     "exception": false,
     "start_time": "2026-04-24T22:33:27.709420+00:00",
     "status": "completed"
    },
    "tags": []
   },
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Mean Absolute Error: 0.12\n",
      "R2 Score (Accuracy): 0.73\n"
     ]
    }
   ],
   "source": [
    "from sklearn.metrics import mean_absolute_error, r2_score\n",
    "\n",
    "mae = mean_absolute_error(y_test, y_pred)\n",
    "r2 = r2_score(y_test, y_pred)\n",
    "\n",
    "print(f\"Mean Absolute Error: {mae:.2f}\")\n",
    "print(f\"R2 Score (Accuracy): {r2:.2f}\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 21,
   "id": "a98bfba5",
   "metadata": {
    "execution": {
     "iopub.execute_input": "2026-04-24T22:33:27.787846Z",
     "iopub.status.busy": "2026-04-24T22:33:27.787467Z",
     "iopub.status.idle": "2026-04-24T22:33:27.973860Z",
     "shell.execute_reply": "2026-04-24T22:33:27.972798Z"
    },
    "papermill": {
     "duration": 0.198802,
     "end_time": "2026-04-24T22:33:27.976272+00:00",
     "exception": false,
     "start_time": "2026-04-24T22:33:27.777470+00:00",
     "status": "completed"
    },
    "tags": []
   },
   "outputs": [
    {
     "data": {
      "image/png": "iVBORw0KGgoAAAANSUhEUgAAAooAAAGzCAYAAACo6TZ0AAAAOnRFWHRTb2Z0d2FyZQBNYXRwbG90bGliIHZlcnNpb24zLjEwLjAsIGh0dHBzOi8vbWF0cGxvdGxpYi5vcmcvlHJYcgAAAAlwSFlzAAAPYQAAD2EBqD+naQAASG5JREFUeJzt3Xl8TPf+x/H3JJHJvgoJIiGxxBqlllhia+2ltFp1CWqprXWV4pZai1It3dxqFZeWtor2qqWKKGqptdY0XCltg1ZJhDYkOb8/+sj8THNCElksr+fjMQ+Zc77zPZ/vmUny9j1LLIZhGAIAAAD+xqGoCwAAAMCdiaAIAAAAUwRFAAAAmCIoAgAAwBRBEQAAAKYIigAAADBFUAQAAIApgiIAAABMERQBAABgiqAI3MMsFouGDBlyy3YLFy6UxWJRQkJCrvpv2rSpqlWrlsfqpLS0NL3wwgsKDg6Wg4ODOnXqlOe+kDsJCQmyWCxauHChbdmECRNksViKrqhCkNfPOnC/IigCd6BPPvlEFotFK1euzLKuZs2aslgs2rx5c5Z1ZcuWVVRUVGGUmC8++OADzZw5U4899pgWLVqkf/7zn/m+jXfeeccuDCH/5fc+Pnr0qCZMmHDXhrmrV69qwoQJio2NLepS7hrJycmaOXOmHnjgAXl6eqps2bIaPny4rly5UtSl3fcIisAdqFGjRpKkbdu22S1PTk7W4cOH5eTkpO3bt9utO3PmjM6cOWN7bW706NFDf/zxh0JCQvJedB5s2rRJpUuX1uuvv64ePXooOjo637dBUMy5sWPH6o8//sj16woiKE6cOPGuDooTJ04kKObCihUrNH36dDVr1kyvv/662rZtq9mzZ2vw4MFFXdp9z6moCwCQValSpVSuXLksQXHHjh0yDEOPP/54lnWZz/MSFB0dHeXo6Jj3gvPo/Pnz8vHxKfTt3q4///xTzs7OcnAo/P9rG4ahP//8U66urvnet5OTk5yc+LWAwtegQQOdPHnS9vOgb9++Sk5O1scff6z58+cXyc8n/IUZReAO1ahRI+3fv99uhmf79u2qWrWq2rRpo507dyojI8NuncViUcOGDbP0tWrVKlWrVk1Wq1VVq1bVunXr7NZnd97W2rVrFR0dLU9PT3l5eenBBx/URx99lKX/o0ePqlmzZnJzc1Pp0qU1Y8aMm44t8/y4zZs368iRI7JYLLJYLLYZmFdffVVRUVHy9/eXq6urateureXLl5v2tWTJEtWtW1dubm7y9fVVkyZN9NVXX0mSQkNDdeTIEW3ZssW2jaZNm9pe+7///U+PP/64/Pz85Obmpvr16+vLL7+06z82NlYWi0XLli3T2LFjVbp0abm5uSk5OVnXr1/XxIkTVaFCBbm4uMjf31+NGjXShg0bbjr+zP39zTffaMCAAfL395eXl5d69uypixcv2rUNDQ1V+/bttX79etWpU0eurq569913JUmXLl3SsGHDFBwcLKvVqvDwcL3yyit2n4vMdr169ZK3t7d8fHwUExOjS5cuZakru3MUb2cfm1m2bJlq165t+1xVr15dc+bMse2bxx9/XJLUrFmzLJ8Ni8WiCRMmZOkzNDRUvXr1slt25MgRNW/eXK6uripTpoymTJmSZd9kWrt2rRo3bix3d3d5enqqXbt2OnLkiF2bXr16ycPDQz///LM6deokDw8PBQQEaMSIEUpPT5f012c7ICBAkjRx4kRb/WY1Z8rJ56hp06am+7VXr14KDQ21W5aRkaE5c+aoevXqcnFxUUBAgFq3bq09e/bYtbvZ+5qb/XL27Fn17t1bZcqUkdVqVVBQkDp27Gj382TPnj1q1aqVihcvLldXV5UrV059+vSxra9UqVKW/zS6uLgoPT1daWlp2e47FDz+6wjcoRo1aqTFixdr165dtl8Q27dvV1RUlKKiopSUlKTDhw+rRo0atnWVK1eWv7+/XT/btm3TihUrNGjQIHl6euqNN95Qly5ddPr06Sxtb7Rw4UL16dNHVatW1ZgxY+Tj46P9+/dr3bp1euqpp2ztLl68qNatW6tz587q2rWrli9frlGjRql69epq06aNad8BAQFavHixXn75ZaWkpGjatGmSpIiICEnSnDlz9Mgjj6h79+66du2ali1bpscff1yrV69Wu3btbP1MnDhREyZMUFRUlCZNmiRnZ2ft2rVLmzZt0sMPP6zZs2dr6NCh8vDw0IsvvihJKlmypCTp3LlzioqK0tWrV/Xss8/K399fixYt0iOPPKLly5fr0Ucftat58uTJcnZ21ogRI5SamipnZ2dNmDBB06ZNU9++fVW3bl0lJydrz5492rdvnx566KFbvsdDhgyRj4+PJkyYoLi4OM2dO1c//vijLZxmiouLU7du3TRgwAD169dPlSpV0tWrVxUdHa2ff/5ZAwYMUNmyZfXtt99qzJgxSkxM1OzZsyX9NQPZsWNHbdu2Tc8884wiIiK0cuVKxcTE3LK+293HZjZs2KBu3bqpRYsWeuWVVyRJx44d0/bt2/Xcc8+pSZMmevbZZ/XGG2/oX//6l+0zkflvTp09e1bNmjVTWlqaRo8eLXd3d82bN890Jnbx4sWKiYlRq1at9Morr+jq1auaO3eu7T9rNwax9PR0tWrVSvXq1dOrr76qr7/+WrNmzVJYWJgGDhyogIAAzZ07VwMHDtSjjz6qzp07S5Lt+9TM7X6O/u7pp5/WwoUL1aZNG/Xt21dpaWnaunWrdu7cqTp16ki69fuam/3SpUsXHTlyREOHDlVoaKjOnz+vDRs26PTp07bnDz/8sAICAjR69Gj5+PgoISFBK1asyHYMu3fv1tKlS9W9e3dZrdZc7wPkIwPAHenIkSOGJGPy5MmGYRjG9evXDXd3d2PRokWGYRhGyZIljbffftswDMNITk42HB0djX79+tn1IclwdnY2Tpw4YVt28OBBQ5Lx5ptv2pYtWLDAkGScOnXKMAzDuHTpkuHp6WnUq1fP+OOPP+z6zMjIsH0dHR1tSDL+85//2JalpqYagYGBRpcuXW45xujoaKNq1apZll+9etXu+bVr14xq1aoZzZs3ty2Lj483HBwcjEcffdRIT0/PtsaqVasa0dHRWbYxbNgwQ5KxdetW27LLly8b5cqVM0JDQ219bt682ZBklC9fPktdNWvWNNq1a3fLcf5d5v6uXbu2ce3aNdvyGTNmGJKMzz//3LYsJCTEkGSsW7fOro/Jkycb7u7uxg8//GC3fPTo0Yajo6Nx+vRpwzAMY9WqVYYkY8aMGbY2aWlpRuPGjQ1JxoIFC2zLx48fb9z4a+F297GZ5557zvDy8jLS0tKybfPpp58akozNmzdnWSfJGD9+fJblISEhRkxMjO155vu7a9cu27Lz588b3t7edp/1y5cvGz4+Plm+d86ePWt4e3vbLY+JiTEkGZMmTbJrW6tWLaN27dq257/++mu2dZrJyecoOjradB/HxMQYISEhtuebNm0yJBnPPvtslraZ71lO3tec7peLFy8akoyZM2dmW/vKlSsNScZ333130zFmOnz4sOHn52fUqVPHSElJydFrUHA49AzcoSIiIuTv72879/DgwYO6cuWK7armqKgo2wUtO3bsUHp6uun5iS1btlRYWJjteY0aNeTl5aX//e9/2W57w4YNunz5skaPHi0XFxe7dX8/NOnh4aF//OMftufOzs6qW7fuTfu/lRtnfS5evKikpCQ1btxY+/btsy1ftWqVMjIy9NJLL2U5VzAnt3hZs2aN6tata7fPPDw81L9/fyUkJOjo0aN27WNiYrLMRvn4+OjIkSOKj4/P1fgy9e/fX8WKFbM9HzhwoJycnLRmzRq7duXKlVOrVq3sln366adq3LixfH199dtvv9keLVu2VHp6ur755hvbOJ2cnDRw4EDbax0dHTV06NBb1ne7+9iMj4+Prly5csvD87drzZo1ql+/vurWrWtbFhAQoO7du9u127Bhgy5duqRu3brZ7UdHR0fVq1fP9O4CzzzzjN3zxo0b39bn/XY/Rzf67LPPZLFYNH78+CzrMt+znLyvOd0vrq6ucnZ2VmxsbJbTJm4cnyStXr1a169fv2n9qamp6tixo3x8fLR27Vq5u7vnavzIfwRF4A5lsVgUFRVlOxdx+/btKlGihMLDwyXZB8XMf82CYtmyZbMs8/X1zfaHuiSdPHlSknJ0j8QyZcpkCQ236v9WVq9erfr168vFxUV+fn62w3lJSUl2NTo4OKhKlSp52saPP/6oSpUqZVmeeYjzxx9/tFterly5LG0nTZqkS5cuqWLFiqpevbpGjhyp77//Psc1VKhQwe65h4eHgoKCspwrarbt+Ph4rVu3TgEBAXaPli1bSvrrQqHMcQQFBcnDw8Pu9WZj/7vb3cdmBg0apIoVK6pNmzYqU6aM+vTpk+Wc2fzw448/Ztm/UtZxZ4az5s2bZ9mXX331lW0/Zso85+9Gt/t5v93P0Y1OnjypUqVKyc/P76ZtbvW+5nS/WK1WvfLKK1q7dq1KliypJk2aaMaMGTp79qytr+joaHXp0kUTJ05U8eLF1bFjRy1YsECpqalZtrtjxw6dPHlSU6ZMUfHixfO0D5C/OEcRuIM1atRI//3vf3Xo0CHb+YmZoqKiNHLkSP3888/atm2bSpUqpfLly2fpI7urBQ3DyJca87v/rVu36pFHHlGTJk30zjvvKCgoSMWKFdOCBQtML6QpLGbntjVp0kQnT57U559/rq+++krvv/++Xn/9df373/9W3759C3TbGRkZeuihh/TCCy+YvqZixYr5tv38VKJECR04cEDr16/X2rVrtXbtWi1YsEA9e/bUokWL8txv5sUkuZV5ccvixYsVGBiYZf3frwIviKtvc/I5slgspt9TeR33reRmvwwbNkwdOnTQqlWrtH79eo0bN07Tpk3Tpk2bVKtWLVksFi1fvlw7d+7Uf//7X61fv159+vTRrFmztHPnTrv/xFy4cEGSFBQUVCDjQu4RFIE72I33U9y+fbuGDRtmW1e7dm1ZrVbFxsZq165datu2bb5tN/NQ9eHDh20zmIXls88+k4uLi9avX293EvuCBQuy1JiRkaGjR48qMjIy2/6yO0QaEhKiuLi4LMuPHz9uW58Tfn5+6t27t3r37q2UlBQ1adJEEyZMyFFQjI+PV7NmzWzPU1JSlJiYmKP3MiwsTCkpKbYZxOyEhIRo48aNSklJsfuFbDZ2s23czj7OjrOzszp06KAOHTooIyNDgwYN0rvvvqtx48YpPDz8pv35+vpmuWL72rVrSkxMtFsWEhJieij37+PO/KyXKFHilvsyp/JyWP5WnyNfX1/Tw9t/n/kOCwvT+vXr9fvvv2c7q5iT9zW3+yUsLEzPP/+8nn/+ecXHxysyMlKzZs3SkiVLbG3q16+v+vXr6+WXX9ZHH32k7t27a9myZXbfK2FhYRo8eLBKly59y22icHDoGbiD1alTRy4uLvrwww/1888/280oWq1WPfDAA3r77bd15cqVPN0/MTsPP/ywPD09NW3aNP3555926/JrJjI7jo6OslgsdjMlCQkJWrVqlV27Tp06ycHBQZMmTcpyy5Mba3R3dze9FUzbtm21e/du7dixw7bsypUrmjdvnkJDQ3N0uDVz9iOTh4eHwsPDTQ+pmZk3b57dOVtz585VWlpatleL36hr167asWOH1q9fn2XdpUuXbLcUadu2rdLS0jR37lzb+vT0dL355pu33Mbt7mMzf99nDg4OtiuCM/db5nlpZn2GhYXZzr/MNG/evCwza23bttXOnTu1e/du27Jff/1VH374oV27Vq1aycvLS1OnTjU9f+7XX3/N0bhu5Obmlm39ZnLyOQoLC9Px48ft6jl48GCWG+936dJFhmFo4sSJWbaT+Z7l5H3N6X65evVqlp8RYWFh8vT0tNV/8eLFLD83MgPq379XypUrpyFDhhAU7yDMKAJ3MGdnZz344IPaunWrrFarateubbc+KipKs2bNkpS3G21nx8vLS6+//rr69u2rBx98UE899ZR8fX118OBBXb169bYOEd5Ku3bt9Nprr6l169Z66qmndP78eb399tsKDw+3O28rPDxcL774oiZPnqzGjRurc+fOslqt+u6771SqVCnbLXdq166tuXPnasqUKQoPD1eJEiXUvHlzjR49WkuXLlWbNm307LPPys/PT4sWLdKpU6f02Wef5ehm2lWqVFHTpk1Vu3Zt+fn5ac+ePVq+fHmO/r629NdMWIsWLdS1a1fFxcXpnXfeUaNGjfTII4/c8rUjR47UF198ofbt26tXr16qXbu2rly5okOHDmn58uVKSEhQ8eLF1aFDBzVs2FCjR49WQkKCqlSpohUrVtid75md293HZvr27avff/9dzZs3V5kyZfTjjz/qzTffVGRkpO380MjISDk6OuqVV15RUlKSrFarmjdvrhIlSqhv37565pln1KVLFz300EM6ePCg1q9fn+V8thdeeEGLFy9W69at9dxzz9lujxMSEmL3OfLy8tLcuXPVo0cPPfDAA3ryyScVEBCg06dP68svv1TDhg311ltv3XJf3cjV1VVVqlTRxx9/rIoVK8rPz0/VqlXL9pzfnHyO+vTpo9dee02tWrXS008/rfPnz+vf//63qlatquTkZFu7Zs2aqUePHnrjjTcUHx+v1q1bKyMjQ1u3blWzZs00ZMiQHL2vOd0vP/zwg+0zXKVKFTk5OWnlypU6d+6cnnzySUnSokWL9M477+jRRx9VWFiYLl++rPfee09eXl5ZZs9Xrlyp3r17a/Pmzbe8HycKSVFdbg0gZ8aMGWNIMqKiorKsW7FihSHJ8PT0NL3diCRj8ODBWZb//VYif789TqYvvvjCiIqKMlxdXQ0vLy+jbt26xtKlS23rs7u9zd9v2ZGd7F4/f/58o0KFCobVajUqV65sLFiwIMutWzJ98MEHRq1atQyr1Wr4+voa0dHRxoYNG2zrz549a7Rr187w9PQ0JNndYuTkyZPGY489Zvj4+BguLi5G3bp1jdWrV9v1n3l7nE8//TTLtqdMmWLUrVvX8PHxMVxdXY3KlSsbL7/8st0tb8xk7u8tW7YY/fv3N3x9fQ0PDw+je/fuxoULF+zahoSEZHvrlMuXLxtjxowxwsPDDWdnZ6N48eJGVFSU8eqrr9rVcOHCBaNHjx6Gl5eX4e3tbfTo0cPYv3//LW+Pkx/7+O+WL19uPPzww0aJEiUMZ2dno2zZssaAAQOMxMREu3bvvfeeUb58ecPR0dHuVjnp6enGqFGjjOLFixtubm5Gq1atjBMnTmT5TBuGYXz//fdGdHS04eLiYpQuXdqYPHmyMX/+fNPP+ubNm41WrVoZ3t7ehouLixEWFmb06tXL2LNnj61NTEyM4e7unmVMZvvt22+/NWrXrm04Ozvf8lY5Of0cLVmyxChfvrzh7OxsREZGGuvXrzf9XktLSzNmzpxpVK5c2XB2djYCAgKMNm3aGHv37rVrd6v3NSf75bfffjMGDx5sVK5c2XB3dze8vb2NevXqGZ988omtj3379hndunUzypYta1itVqNEiRJG+/bt7fZtpszvDbNbI6FoWAyjgI8jAQDsLFy4UL1799Z3331nuwEyANyJOEcRAAAApgiKAAAAMEVQBAAAgCnOUQQAAIApZhQBAABgiqAIAAAAU9xwG3mWkZGhX375RZ6ennn6k1UAAKDwGYahy5cvq1SpUrf84wIEReTZL7/8ouDg4KIuAwAA5MGZM2dUpkyZm7YhKCLPPD09Jf31QfPy8iriagAAQE4kJycrODjY9nv8ZgiKyLPMw81eXl4ERQAA7jI5OW2Mi1kAAABgiqAIAAAAUwRFAAAAmOIcRdy2JmOXytHqards78yeRVQNAADIL8woAgAAwBRBEQAAAKYIigAAADBFUAQAAIApgiIAAABMERQBAABgiqAIAAAAUwRFAAAAmCIoAgAAwBRBEQAAAKYIigAAADBFUAQAAIApgiIAAABMERQBAABgiqAIAAAAUwRFAAAAmCIoAgAAwBRBEQAAAKYIigAAADBFUCxivXr1UqdOnbJdP2HCBEVGRmbbvmnTpho2bFiOthUaGqrZs2fftI3FYtGqVaty1B8AALi3ORV1Abi5ESNGaOjQofnS13fffSd3d/d86QsAANz7CIp3OA8PD3l4eORLXwEBAfnSDwAAuD9w6LmQLF++XNWrV5erq6v8/f3VsmVLXblyJUu77777TgEBAXrllVckZT30fDv+fug5Pj5eTZo0kYuLi6pUqaINGzbc9PWpqalKTk62ewAAgHsXM4qFIDExUd26ddOMGTP06KOP6vLly9q6dasMw7Brt2nTJnXu3FkzZsxQ//79C7SmjIwMde7cWSVLltSuXbuUlJR0y3Mdp02bpokTJxZoXQAA4M5BUCwEiYmJSktLU+fOnRUSEiJJql69ul2blStXqmfPnnr//ff1xBNPFHhNX3/9tY4fP67169erVKlSkqSpU6eqTZs22b5mzJgxGj58uO15cnKygoODC7xWAABQNAiKhaBmzZpq0aKFqlevrlatWunhhx/WY489Jl9fX0nSrl27tHr1ai1fvvymV0Dnp2PHjik4ONgWEiWpQYMGN32N1WqV1Wot6NIAAMAdgnMUC4Gjo6M2bNigtWvXqkqVKnrzzTdVqVIlnTp1SpIUFhamypUr64MPPtD169eLuFoAAIC/EBQLicViUcOGDTVx4kTt379fzs7OWrlypSSpePHi2rRpk06cOKGuXbsWSliMiIjQmTNnlJiYaFu2c+fOAt8uAAC4exAUC8GuXbs0depU7dmzR6dPn9aKFSv066+/KiIiwtamRIkS2rRpk44fP65u3bopLS2tQGtq2bKlKlasqJiYGB08eFBbt27Viy++WKDbBAAAdxeCYiHw8vLSN998o7Zt26pixYoaO3asZs2aleXCkcDAQG3atEmHDh1S9+7dlZ6eXmA1OTg4aOXKlfrjjz9Ut25d9e3bVy+//HKBbQ8AANx9LMbf79EC5FBycrK8vb1Vc+i/5Wh1tVu3d2bPIqoKAADcTObv76SkJHl5ed20LTOKAAAAMEVQvEds3brV9uf+zB4AAAC5xX0U7xF16tTRgQMHiroMAABwDyEo3iNcXV0VHh5e1GUAAIB7CIeeAQAAYIqgCAAAAFMERQAAAJgiKAIAAMAUQREAAACmCIoAAAAwRVAEAACAKYIiAAAATBEUAQAAYIqgCAAAAFMERQAAAJgiKAIAAMAUQREAAACmnIq6ANz9vpnSTV5eXkVdBgAAyGfMKAIAAMAUQREAAACmCIoAAAAwRVAEAACAKYIiAAAATBEUAQAAYIqgCAAAAFMERQAAAJgiKAIAAMAUQREAAACmCIoAAAAwxd96xm1rMnapHK2ukqS9M3sWcTUAACC/MKMIAAAAUwRFAAAAmCIoAgAAwBRBEQAAAKYIigAAADBFUAQAAIApgiIAAABMERQBAABgiqAIAAAAUwRFAAAAmCIoAgAAwBRBEQAAAKYIigAAADBFUAQAAIApgiIAAABMERQBAABgiqAIAAAAUwRFAAAAmCIoAgAAwBRB8T7Rq1cvderU6aZtmjZtqmHDhhVKPQAA4M7nVNQFoHDMmTNHhmEUdRkAAOAuQlC8B6Snp8tiscjBIfsJYm9v70KsCAAA3As49FxAQkNDNXv2bLtlkZGRmjBhggzD0IQJE1S2bFlZrVaVKlVKzz77rK1damqqRowYodKlS8vd3V316tVTbGysbf3ChQvl4+OjL774QlWqVJHVatXp06dvWs/fDz1fuXJFPXv2lIeHh4KCgjRr1qz8GDYAALiHMKNYBD777DO9/vrrWrZsmapWraqzZ8/q4MGDtvVDhgzR0aNHtWzZMpUqVUorV65U69atdejQIVWoUEGSdPXqVb3yyit6//335e/vrxIlSuSqhpEjR2rLli36/PPPVaJECf3rX//Svn37FBkZme1rUlNTlZqaanuenJycu4EDAIC7CkGxCJw+fVqBgYFq2bKlihUrprJly6pu3bq2dQsWLNDp06dVqlQpSdKIESO0bt06LViwQFOnTpUkXb9+Xe+8845q1qyZ6+2npKRo/vz5WrJkiVq0aCFJWrRokcqUKXPT102bNk0TJ07M9fYAAMDdiUPPReDxxx/XH3/8ofLly6tfv35auXKl0tLSJEmHDh1Senq6KlasKA8PD9tjy5YtOnnypK0PZ2dn1ahRI0/bP3nypK5du6Z69erZlvn5+alSpUo3fd2YMWOUlJRke5w5cyZP2wcAAHcHZhQLiIODQ5arjK9fvy5JCg4OVlxcnL7++mtt2LBBgwYN0syZM7VlyxalpKTI0dFRe/fulaOjo93rPTw8bF+7urrKYrEU/EBuYLVaZbVaC3WbAACg6BAUC0hAQIASExNtz5OTk3Xq1Cnbc1dXV3Xo0EEdOnTQ4MGDVblyZR06dEi1atVSenq6zp8/r8aNGxdIbWFhYSpWrJh27dqlsmXLSpIuXryoH374QdHR0QWyTQAAcPchKBaQ5s2ba+HCherQoYN8fHz00ksv2WYIFy5cqPT0dNWrV09ubm5asmSJXF1dFRISIn9/f3Xv3l09e/bUrFmzVKtWLf3666/auHGjatSooXbt2t12bR4eHnr66ac1cuRI24UwL7744k1vrwMAAO4/BMUCMmbMGJ06dUrt27eXt7e3Jk+ebJtR9PHx0fTp0zV8+HClp6erevXq+u9//yt/f39J0oIFCzRlyhQ9//zz+vnnn1W8eHHVr19f7du3z7f6Zs6cqZSUFHXo0EGenp56/vnnlZSUlG/9AwCAu5/F4M91II+Sk5Pl7e2tmkP/LUerqyRp78yeRVwVAAC4mczf30lJSfLy8rppW441AgAAwBRB8R5x4610/v7YunVrUZcHAADuQpyjeI84cOBAtutKly5deIUAAIB7BkHxHhEeHl7UJQAAgHsMh54BAABgiqAIAAAAUwRFAAAAmCIoAgAAwBRBEQAAAKYIigAAADBFUAQAAIApgiIAAABMERQBAABgiqAIAAAAUwRFAAAAmCIoAgAAwBRBEQAAAKYIigAAADDlVNQF4O73zZRu8vLyKuoyAABAPmNGEQAAAKYIigAAADBFUAQAAIApgiIAAABMERQBAABgiqAIAAAAUwRFAAAAmCIoAgAAwBRBEQAAAKYIigAAADBFUAQAAIAp/tYzbluTsUvlaHW9aZu9M3sWUjUAACC/MKMIAAAAUwRFAAAAmCIoAgAAwBRBEQAAAKYIigAAADBFUAQAAIApgiIAAABMERQBAABgiqAIAAAAUwRFAAAAmCIoAgAAwBRBEQAAAKYIigAAADBFUAQAAIApgiIAAABMERQBAABgiqAIAAAAUwRFAAAAmCIoAgAAwBRBMR81bdpUw4YNK5Jtx8bGymKx6NKlS0WyfQAAcO8hKN6FzAJpVFSUEhMT5e3tXTRFAQCAew5B8Q5y/fr1PL/W2dlZgYGBslgs+VgRAAC4nxEU8+jKlSvq2bOnPDw8FBQUpFmzZtmtt1gsWrVqld0yHx8fLVy4UJKUkJAgi8Wijz/+WNHR0XJxcdGHH36oCxcuqFu3bipdurTc3NxUvXp1LV261NZHr169tGXLFs2ZM0cWi0UWi0UJCQmmh54/++wzVa1aVVarVaGhoVlqDA0N1dSpU9WnTx95enqqbNmymjdvXr7uJwAAcPciKObRyJEjtWXLFn3++ef66quvFBsbq3379uW6n9GjR+u5557TsWPH1KpVK/3555+qXbu2vvzySx0+fFj9+/dXjx49tHv3bknSnDlz1KBBA/Xr10+JiYlKTExUcHBwln737t2rrl276sknn9ShQ4c0YcIEjRs3zhZUM82aNUt16tTR/v37NWjQIA0cOFBxcXGmtaampio5OdnuAQAA7l1ORV3A3SglJUXz58/XkiVL1KJFC0nSokWLVKZMmVz3NWzYMHXu3Nlu2YgRI2xfDx06VOvXr9cnn3yiunXrytvbW87OznJzc1NgYGC2/b722mtq0aKFxo0bJ0mqWLGijh49qpkzZ6pXr162dm3bttWgQYMkSaNGjdLrr7+uzZs3q1KlSln6nDZtmiZOnJjrMQIAgLsTM4p5cPLkSV27dk316tWzLfPz8zMNV7dSp04du+fp6emaPHmyqlevLj8/P3l4eGj9+vU6ffp0rvo9duyYGjZsaLesYcOGio+PV3p6um1ZjRo1bF9bLBYFBgbq/Pnzpn2OGTNGSUlJtseZM2dyVRMAALi7MKNYQCwWiwzDsFtmdrGKu7u73fOZM2dqzpw5mj17tqpXry53d3cNGzZM165dK5A6ixUrZvfcYrEoIyPDtK3VapXVai2QOgAAwJ2HGcU8CAsLU7FixbRr1y7bsosXL+qHH36wPQ8ICFBiYqLteXx8vK5evXrLvrdv366OHTvqH//4h2rWrKny5cvb9Sv9dYXzjbOCZiIiIrR9+/YsfVesWFGOjo63rAMAAIAZxTzw8PDQ008/rZEjR8rf318lSpTQiy++KAeH/8/dzZs311tvvaUGDRooPT1do0aNyjJ7Z6ZChQpavny5vv32W/n6+uq1117TuXPnVKVKFVub0NBQ7dq1SwkJCfLw8JCfn1+Wfp5//nk9+OCDmjx5sp544gnt2LFDb731lt5555382QkAAOCex4xiHs2cOVONGzdWhw4d1LJlSzVq1Ei1a9e2rZ81a5aCg4PVuHFjPfXUUxoxYoTc3Nxu2e/YsWP1wAMPqFWrVmratKkCAwPVqVMnuzYjRoyQo6OjqlSpooCAANPzFx944AF98sknWrZsmapVq6aXXnpJkyZNsruQBQAA4GYsxt9PpANyKDk5Wd7e3qo59N9ytLretO3emT0LqSoAAHAzmb+/k5KS5OXlddO2zCgCAADAFEERAAAApgiKAAAAMEVQBAAAgCmCIgAAAEwRFAEAAGCKoAgAAABTBEUAAACYIigCAADAFEERAAAApgiKAAAAMEVQBAAAgCmCIgAAAEwRFAEAAGCKoAgAAABTBEUAAACYIigCAADAlFNRF4C73zdTusnLy6uoywAAAPmMGUUAAACYIigCAADAFEERAAAApgiKAAAAMEVQBAAAgCmCIgAAAEwRFAEAAGCKoAgAAABTBEUAAACYIigCAADAFEERAAAApgiKAAAAMOVU1AXg7tdk7FI5Wl2Lugzkwt6ZPYu6BADAXYAZRQAAAJgiKAIAAMAUQREAAACmCIoAAAAwRVAEAACAKYIiAAAATBEUAQAAYIqgCAAAAFMERQAAAJgiKAIAAMAUQREAAACmCIoAAAAwRVAEAACAKYIiAAAATBEUAQAAYIqgCAAAAFMERQAAAJgiKAIAAMAUQREAAACm7uug2LRpUw0bNizb9RaLRatWrSq0egAAAO4k93VQvJXExES1adMmx+0XLlwoHx+fgiuogMTGxspisejSpUtFXQoAALiDOBV1AXeywMDAoi4BAACgyNz3M4oZGRl64YUX5Ofnp8DAQE2YMMG27sZDzwkJCbJYLFqxYoWaNWsmNzc31axZUzt27JD016xc7969lZSUJIvFIovFYtdXdlJTUzVq1CgFBwfLarUqPDxc8+fPt63fsmWL6tatK6vVqqCgII0ePVppaWm29aGhoZo9e7Zdn5GRkVnG8f777+vRRx+Vm5ubKlSooC+++MI2rmbNmkmSfH19ZbFY1KtXr2xrTU5OtnsAAIB7130fFBctWiR3d3ft2rVLM2bM0KRJk7Rhw4Zs27/44osaMWKEDhw4oIoVK6pbt25KS0tTVFSUZs+eLS8vLyUmJioxMVEjRoy45fZ79uyppUuX6o033tCxY8f07rvvysPDQ5L0888/q23btnrwwQd18OBBzZ07V/Pnz9eUKVNyPc6JEyeqa9eu+v7779W2bVt1795dv//+u4KDg/XZZ59JkuLi4pSYmKg5c+aY9jFt2jR5e3vbHsHBwbmuAwAA3D3u+0PPNWrU0Pjx4yVJFSpU0FtvvaWNGzfqoYceMm0/YsQItWvXTtJf4atq1ao6ceKEKleuLG9vb1kslhwfsv7hhx/0ySefaMOGDWrZsqUkqXz58rb177zzjoKDg/XWW2/JYrGocuXK+uWXXzRq1Ci99NJLcnDIec7v1auXunXrJkmaOnWq3njjDe3evVutW7eWn5+fJKlEiRI3PcdyzJgxGj58uO15cnIyYREAgHvYfT+jWKNGDbvnQUFBOn/+fI7aBwUFSdJN29/MgQMH5OjoqOjoaNP1x44dU4MGDWSxWGzLGjZsqJSUFP3000+52taNdbu7u8vLyyvXdVutVnl5edk9AADAveu+D4rFihWze26xWJSRkZGj9pkB7mbtb8bV1TVPr7uRg4ODDMOwW3b9+vUs7XI7TgAAgPs+KOYnZ2dnpaen57h99erVlZGRoS1btpiuj4iI0I4dO+yC4Pbt2+Xp6akyZcpIkgICApSYmGhbn5ycrFOnTuW6bkm5qh0AANz7CIr5KDQ0VCkpKdq4caN+++03Xb169ZbtY2Ji1KdPH61atUqnTp1SbGysPvnkE0nSoEGDdObMGQ0dOlTHjx/X559/rvHjx2v48OG28xObN2+uxYsXa+vWrTp06JBiYmLk6OiYq7pDQkJksVi0evVq/frrr0pJScnbDgAAAPcUgmI+ioqK0jPPPKMnnnhCAQEBmjFjxi1fM3fuXD322GMaNGiQKleurH79+unKlSuSpNKlS2vNmjXavXu3atasqWeeeUZPP/20xo4da3v9mDFjFB0drfbt26tdu3bq1KmTwsLCclV36dKlNXHiRI0ePVolS5bUkCFDcjdwAABwT7IYfz/BDcih5ORkeXt7q+bQf8vRevvnW6Lw7J3Zs6hLAAAUkczf30lJSbe8MJUZRQAAAJgiKBagrVu3ysPDI9sHAADAney+v+F2QapTp44OHDhQ1GUAAADkCUGxALm6uio8PLyoywAAAMgTDj0DAADAFEERAAAApgiKAAAAMEVQBAAAgCmCIgAAAEwRFAEAAGCKoAgAAABTBEUAAACYIigCAADAFEERAAAApgiKAAAAMEVQBAAAgCmCIgAAAEw5FXUBuPt9M6WbvLy8iroMAACQz5hRBAAAgCmCIgAAAEwRFAEAAGCKoAgAAABTBEUAAACYIigCAADAFEERAAAApgiKAAAAMEVQBAAAgCmCIgAAAEwRFAEAAGCKv/WM29Zk7FI5Wl2LugwAAO4pe2f2LOoSmFEEAACAOYIiAAAATBEUAQAAYIqgCAAAAFMERQAAAJgiKAIAAMAUQREAAACmCIoAAAAwRVAEAACAKYIiAAAATBEUAQAAYIqgCAAAAFMERQAAAJgiKAIAAMAUQREAAACmCIoAAAAwRVAEAACAKYIiAAAATBEUAQAAYIqgCAAAAFN3TVBMSEiQxWLRgQMH7Jb36tVLnTp1KpKazMTGxspisejSpUtFXUquZLd/AQDA/euuCYoAAAAoXHdUUFy3bp0aNWokHx8f+fv7q3379jp58qQkqVy5cpKkWrVqyWKxqGnTppowYYIWLVqkzz//XBaLRRaLRbGxsZKkM2fOqGvXrvLx8ZGfn586duyohIQE27YyZyKnTp2qkiVLysfHR5MmTVJaWppGjhwpPz8/lSlTRgsWLLC9JnPWbdmyZYqKipKLi4uqVaumLVu22NY3a9ZMkuTr6yuLxaJevXrdctwZGRmaMWOGwsPDZbVaVbZsWb388su29YcOHVLz5s3l6uoqf39/9e/fXykpKbb1TZs21bBhw+z67NSpk922Q0NDNXXqVPXp00eenp4qW7as5s2bZ1tvtn8BAMD97Y4KileuXNHw4cO1Z88ebdy4UQ4ODnr00UeVkZGh3bt3S5K+/vprJSYmasWKFRoxYoS6du2q1q1bKzExUYmJiYqKitL169fVqlUreXp6auvWrdq+fbs8PDzUunVrXbt2zba9TZs26ZdfftE333yj1157TePHj1f79u3l6+urXbt26ZlnntGAAQP0008/2dU5cuRIPf/889q/f78aNGigDh066MKFCwoODtZnn30mSYqLi1NiYqLmzJlzy3GPGTNG06dP17hx43T06FF99NFHKlmypG2ftGrVSr6+vvruu+/06aef6uuvv9aQIUNyvX9nzZqlOnXqaP/+/Ro0aJAGDhyouLg4STLdv3+Xmpqq5ORkuwcAALh33VFBsUuXLurcubPCw8MVGRmpDz74QIcOHdLRo0cVEBAgSfL391dgYKD8/Pzk4eEhV1dXWa1WBQYGKjAwUM7Ozvr444+VkZGh999/X9WrV1dERIQWLFig06dP22YcJcnPz09vvPGGKlWqpD59+qhSpUq6evWq/vWvf6lChQoaM2aMnJ2dtW3bNrs6hwwZoi5duigiIkJz586Vt7e35s+fL0dHR/n5+UmSSpQoocDAQHl7e990zJcvX9acOXM0Y8YMxcTEKCwsTI0aNVLfvn0lSR999JH+/PNP/ec//1G1atXUvHlzvfXWW1q8eLHOnTuXq/3btm1bDRo0SOHh4Ro1apSKFy+uzZs3S5Lp/v27adOmydvb2/YIDg7O1fYBAMDd5Y4KivHx8erWrZvKly8vLy8vhYaGSpJOnz6dq34OHjyoEydOyNPTUx4eHvLw8JCfn5/+/PNP26FsSapataocHP5/F5QsWVLVq1e3PXd0dJS/v7/Onz9v13+DBg1sXzs5OalOnTo6duxYrmrMdOzYMaWmpqpFixbZrq9Zs6bc3d1tyxo2bKiMjAzbbGBO1ahRw/a1xWJRYGBglrHdzJgxY5SUlGR7nDlzJlfbBwAAdxenoi7gRh06dFBISIjee+89lSpVShkZGapWrZrd4eKcSElJUe3atfXhhx9mWZc5cyZJxYoVs1tnsVhMl2VkZORq+7nh6up62304ODjIMAy7ZdevX8/S7nbHZrVaZbVa81YkAAC469wxM4oXLlxQXFycxo4dqxYtWigiIkIXL160rXd2dpYkpaen273O2dk5y7IHHnhA8fHxKlGihMLDw+0etzoUnBM7d+60fZ2Wlqa9e/cqIiLipnVmp0KFCnJ1ddXGjRtN10dEROjgwYO6cuWKbdn27dvl4OCgSpUqSfor/CYmJtrWp6en6/Dhw7kaU27rBgAA9747Jij6+vrK399f8+bN04kTJ7Rp0yYNHz7ctr5EiRJydXXVunXrdO7cOSUlJUn662re77//XnFxcfrtt990/fp1de/eXcWLF1fHjh21detWnTp1SrGxsXr22WezXJiSF2+//bZWrlyp48ePa/Dgwbp48aL69OkjSQoJCZHFYtHq1av166+/2l2dbMbFxUWjRo3SCy+8oP/85z86efKkdu7cqfnz50uSunfvLhcXF8XExOjw4cPavHmzhg4dqh49etgueGnevLm+/PJLffnllzp+/LgGDhyY6/s4Zrd/AQDA/euOCYoODg5atmyZ9u7dq2rVqumf//ynZs6caVvv5OSkN954Q++++65KlSqljh07SpL69eunSpUqqU6dOgoICND27dvl5uamb775RmXLllXnzp0VERGhp59+Wn/++ae8vLxuu9bp06dr+vTpqlmzprZt26YvvvhCxYsXlySVLl1aEydO1OjRo1WyZMkcXZ08btw4Pf/883rppZcUERGhJ554wnbuoJubm9avX6/ff/9dDz74oB577DG1aNFCb731lu31ffr0UUxMjHr27Kno6GiVL1/edpuenMpu/wIAgPuXxfj7yW3IVkJCgsqVK6f9+/crMjKyqMspcsnJyfL29lbNof+Wo/X2z7UEAAD/b+/MngXSb+bv76SkpFtOoN0xM4oAAAC4sxAUC9jp06dtt+gxe+T21j8AAACF5Y66Pc6dLjQ0NMttaG6lVKlSOnDgwE3XAwAA3IkIigXMyclJ4eHhRV0GAABArnHoGQAAAKYIigAAADBFUAQAAIApgiIAAABMERQBAABgiqAIAAAAUwRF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\n",
      "text/plain": [
       "<Figure size 640x480 with 1 Axes>"
      ]
     },
     "metadata": {},
     "output_type": "display_data"
    }
   ],
   "source": [
    "importances = model.feature_importances_\n",
    "sns.barplot(x=importances, y=['skill_id', 'user_id', 'duration', 'hint_count', 'attempt_count', 'ms_first_response'])\n",
    "plt.title('Which factors predict student success?')\n",
    "plt.show()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 22,
   "id": "b24e86fe",
   "metadata": {
    "execution": {
     "iopub.execute_input": "2026-04-24T22:33:27.997068Z",
     "iopub.status.busy": "2026-04-24T22:33:27.996625Z",
     "iopub.status.idle": "2026-04-24T22:33:28.031762Z",
     "shell.execute_reply": "2026-04-24T22:33:28.030550Z"
    },
    "papermill": {
     "duration": 0.047869,
     "end_time": "2026-04-24T22:33:28.033842+00:00",
     "exception": false,
     "start_time": "2026-04-24T22:33:27.985973+00:00",
     "status": "completed"
    },
    "tags": []
   },
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Student: 61394 | Skill: Rounding\n",
      "Predicted Success Probability: 0.00\n",
      "Recommendation: Show Video Tutorial (Student is struggling)\n"
     ]
    }
   ],
   "source": [
    "def get_recommendation(student_id, skill_name):\n",
    "    \n",
    "    predicted_score = model.predict(X_test.iloc[0:1])[0]\n",
    "    \n",
    "    print(f\"Student: {student_id} | Skill: {skill_name}\")\n",
    "    print(f\"Predicted Success Probability: {predicted_score:.2f}\")\n",
    "    \n",
    "    if predicted_score < 0.4:\n",
    "        return \"Recommendation: Show Video Tutorial (Student is struggling)\"\n",
    "    elif predicted_score < 0.7:\n",
    "        return \"Recommendation: Provide Similar Practice Problem\"\n",
    "    else:\n",
    "        return \"Recommendation: Level Up! (Student has mastered this)\"\n",
    "\n",
    "print(get_recommendation(61394, \"Rounding\"))"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 23,
   "id": "2e1a97a3",
   "metadata": {
    "execution": {
     "iopub.execute_input": "2026-04-24T22:33:28.054390Z",
     "iopub.status.busy": "2026-04-24T22:33:28.053632Z",
     "iopub.status.idle": "2026-04-24T22:33:28.070005Z",
     "shell.execute_reply": "2026-04-24T22:33:28.068846Z"
    },
    "papermill": {
     "duration": 0.029023,
     "end_time": "2026-04-24T22:33:28.072091+00:00",
     "exception": false,
     "start_time": "2026-04-24T22:33:28.043068+00:00",
     "status": "completed"
    },
    "tags": []
   },
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "/kaggle/input/datasets/anhtu96/ednet-kt34/KT4_merged.feather\n",
      "/kaggle/input/datasets/anhtu96/ednet-kt34/KT3_merged.feather\n",
      "/kaggle/input/datasets/tandooriwick/black-mamba/KT4_merged.feather\n",
      "/kaggle/input/datasets/tandooriwick/black-mamba/KT3_merged.feather\n",
      "/kaggle/input/datasets/tandooriwick/black-mamba/2012-2013-data-with-predictions-4-final.csv\n",
      "/kaggle/input/datasets/tandooriwick/skillify/2012-2013-data-with-predictions-4-final.csv\n",
      "/kaggle/input/models/google/gemma-4/transformers/gemma-4-26b-a4b/1/model.safetensors.index.json\n",
      "/kaggle/input/models/google/gemma-4/transformers/gemma-4-26b-a4b/1/config.json\n",
      "/kaggle/input/models/google/gemma-4/transformers/gemma-4-26b-a4b/1/model-00001-of-00002.safetensors\n",
      "/kaggle/input/models/google/gemma-4/transformers/gemma-4-26b-a4b/1/model-00002-of-00002.safetensors\n",
      "/kaggle/input/models/google/gemma-4/transformers/gemma-4-26b-a4b/1/README.md\n",
      "/kaggle/input/models/google/gemma-4/transformers/gemma-4-26b-a4b/1/tokenizer.json\n",
      "/kaggle/input/models/google/gemma-4/transformers/gemma-4-26b-a4b/1/tokenizer_config.json\n",
      "/kaggle/input/models/google/gemma-4/transformers/gemma-4-26b-a4b/1/processor_config.json\n",
      "/kaggle/input/models/google/gemma-4/transformers/gemma-4-26b-a4b/1/generation_config.json\n"
     ]
    }
   ],
   "source": [
    "import os\n",
    "for dirname, _, filenames in os.walk('/kaggle/input'):\n",
    "    for filename in filenames:\n",
    "        print(os.path.join(dirname, filename))"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 24,
   "id": "d5350f17",
   "metadata": {
    "execution": {
     "iopub.execute_input": "2026-04-24T22:33:28.093056Z",
     "iopub.status.busy": "2026-04-24T22:33:28.092629Z",
     "iopub.status.idle": "2026-04-24T22:34:50.159946Z",
     "shell.execute_reply": "2026-04-24T22:34:50.158926Z"
    },
    "papermill": {
     "duration": 82.080136,
     "end_time": "2026-04-24T22:34:50.161938+00:00",
     "exception": false,
     "start_time": "2026-04-24T22:33:28.081802+00:00",
     "status": "completed"
    },
    "tags": []
   },
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "✅ ASSISTments loaded successfully!\n",
      "✅ EdNet loaded successfully!\n"
     ]
    }
   ],
   "source": [
    "import pandas as pd\n",
    "\n",
    "# 1. \n",
    "assist_path = '/kaggle/input/datasets/tandooriwick/black-mamba/2012-2013-data-with-predictions-4-final.csv'\n",
    "ednet_path = '/kaggle/input/datasets/tandooriwick/black-mamba/KT3_merged.feather'\n",
    "\n",
    "# 2. Load ASSISTments\n",
    "try:\n",
    "    data = pd.read_csv(assist_path)\n",
    "    print(\"✅ ASSISTments loaded successfully!\")\n",
    "except FileNotFoundError:\n",
    "    print(\"❌ Still can't find ASSISTments. Looking for alternative paths...\")\n",
    "    # This automatically finds the file if the folder name is slightly different\n",
    "    import os\n",
    "    for root, dirs, files in os.walk('/kaggle/input'):\n",
    "        for file in files:\n",
    "            if \"2012-2013\" in file:\n",
    "                assist_path = os.path.join(root, file)\n",
    "                data = pd.read_csv(assist_path)\n",
    "                print(f\"✅ Found and loaded at: {assist_path}\")\n",
    "\n",
    "# 3. Load EdNet (KT3)\n",
    "try:\n",
    "    ednet_data = pd.read_feather(ednet_path)\n",
    "    print(\"✅ EdNet loaded successfully!\")\n",
    "except Exception as e:\n",
    "    print(f\"❌ EdNet error: {e}\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 25,
   "id": "ba23efb7",
   "metadata": {
    "execution": {
     "iopub.execute_input": "2026-04-24T22:34:50.182789Z",
     "iopub.status.busy": "2026-04-24T22:34:50.181890Z",
     "iopub.status.idle": "2026-04-24T22:36:23.884834Z",
     "shell.execute_reply": "2026-04-24T22:36:23.883010Z"
    },
    "papermill": {
     "duration": 93.727603,
     "end_time": "2026-04-24T22:36:23.898759+00:00",
     "exception": false,
     "start_time": "2026-04-24T22:34:50.171156+00:00",
     "status": "completed"
    },
    "tags": []
   },
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "✅ ASSISTments Loaded.\n",
      "🔄 Sampling EdNet to stay under RAM limits...\n",
      "✅ EdNet Sampled and Cleaned.\n"
     ]
    }
   ],
   "source": [
    "import pandas as pd\n",
    "import os\n",
    "import gc\n",
    "\n",
    "# 1. Re-find the files (in case the kernel restarted)\n",
    "def find_file(name_subset):\n",
    "    for root, dirs, files in os.walk('/kaggle/input'):\n",
    "        for file in files:\n",
    "            if name_subset in file:\n",
    "                return os.path.join(root, file)\n",
    "    return None\n",
    "\n",
    "assist_path = find_file(\"2012-2013\")\n",
    "ednet_path = find_file(\"KT3_merged.feather\")\n",
    "\n",
    "# 2. Clear old variables to free up RAM\n",
    "gc.collect()\n",
    "\n",
    "# 3. Load ASSISTments (Small, so we load the whole thing)\n",
    "if assist_path:\n",
    "    df_a = pd.read_csv(assist_path)\n",
    "    print(\"✅ ASSISTments Loaded.\")\n",
    "\n",
    "# 4. Load EdNet (BIG - We sample BEFORE it hits 30GB)\n",
    "if ednet_path:\n",
    "    print(\"🔄 Sampling EdNet to stay under RAM limits...\")\n",
    "    # We use a smaller sample of 500k rows first to be absolutely safe\n",
    "    df_e = pd.read_feather(ednet_path).sample(n=500000, random_state=42)\n",
    "    \n",
    "    # Immediately drop unneeded columns and create target\n",
    "    df_e['target'] = pd.factorize(df_e['user_answer'])[0]\n",
    "    df_e = df_e[['timestamp', 'user_id', 'item_id', 'target']]\n",
    "    \n",
    "    print(\"✅ EdNet Sampled and Cleaned.\")\n",
    "    gc.collect() # Final cleanup"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 26,
   "id": "75885cf3",
   "metadata": {
    "execution": {
     "iopub.execute_input": "2026-04-24T22:36:23.920408Z",
     "iopub.status.busy": "2026-04-24T22:36:23.920042Z",
     "iopub.status.idle": "2026-04-24T22:41:51.428222Z",
     "shell.execute_reply": "2026-04-24T22:41:51.427107Z"
    },
    "papermill": {
     "duration": 327.531592,
     "end_time": "2026-04-24T22:41:51.440178+00:00",
     "exception": false,
     "start_time": "2026-04-24T22:36:23.908586+00:00",
     "status": "completed"
    },
    "tags": []
   },
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "🚀 Training ASSISTments Model...\n",
      "🚀 Training EdNet Model...\n",
      "✅ SUCCESS: Both models are trained and ready for analysis!\n"
     ]
    }
   ],
   "source": [
    "from sklearn.ensemble import RandomForestRegressor\n",
    "from sklearn.model_selection import train_test_split\n",
    "import pandas as pd\n",
    "\n",
    "# 1. Initialize the Models\n",
    "# Using n_jobs=-1 uses all CPU cores to speed up training\n",
    "model_a = RandomForestRegressor(n_estimators=50, max_depth=10, n_jobs=-1, random_state=42)\n",
    "model_e = RandomForestRegressor(n_estimators=50, max_depth=10, n_jobs=-1, random_state=42)\n",
    "\n",
    "# 2. Final Data Check & Preparation for EdNet\n",
    "# We ensure item_id and others are numeric (the fix for the 'e5523' error)\n",
    "for col in ['item_id', 'action_type', 'user_answer']:\n",
    "    if col in df_e.columns and df_e[col].dtype == 'object':\n",
    "        df_e[col] = pd.factorize(df_e[col])[0]\n",
    "\n",
    "# 3. Define Features and Targets\n",
    "features_a = ['skill_id', 'user_id', 'hint_count', 'attempt_count', 'ms_first_response']\n",
    "X_a = df_a[features_a].fillna(0)\n",
    "y_a = df_a['correct']\n",
    "\n",
    "features_e = ['timestamp', 'user_id', 'item_id']\n",
    "X_e = df_e[features_e].fillna(0)\n",
    "y_e = df_e['target']\n",
    "\n",
    "# 4. Split and Train\n",
    "print(\"🚀 Training ASSISTments Model...\")\n",
    "X_train_a, X_test_a, y_train_a, y_test_a = train_test_split(X_a, y_a, test_size=0.2, random_state=42)\n",
    "model_a.fit(X_train_a, y_train_a)\n",
    "\n",
    "print(\"🚀 Training EdNet Model...\")\n",
    "X_train_e, X_test_e, y_train_e, y_test_e = train_test_split(X_e, y_e, test_size=0.2, random_state=42)\n",
    "model_e.fit(X_train_e, y_train_e)\n",
    "\n",
    "print(\"✅ SUCCESS: Both models are trained and ready for analysis!\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 27,
   "id": "edc91f92",
   "metadata": {
    "execution": {
     "iopub.execute_input": "2026-04-24T22:41:51.461556Z",
     "iopub.status.busy": "2026-04-24T22:41:51.460860Z",
     "iopub.status.idle": "2026-04-24T22:41:51.817836Z",
     "shell.execute_reply": "2026-04-24T22:41:51.816623Z"
    },
    "papermill": {
     "duration": 0.370108,
     "end_time": "2026-04-24T22:41:51.819912+00:00",
     "exception": false,
     "start_time": "2026-04-24T22:41:51.449804+00:00",
     "status": "completed"
    },
    "tags": []
   },
   "outputs": [
    {
     "data": {
      "image/png": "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I+rZs6e8vb3l5eWlXr162dyCaLFYdOnSJc2bN89aw/Wrtk6cOKHevXvL399fTk5OqlSpkj799FObsTJvH1ywYIFGjhypYsWKydXVVcnJyfrrr780dOhQValSRe7u7vL09FSLFi20d+/eLDVfuXJFUVFRKleunJydnVWkSBF16NBBcXFxSkhIkK+vryRpzJgx1lqjoqJszvd6aWlpGjdunIKDg+Xk5KSSJUvq9ddfV2pqqk2/zNsvt2zZolq1asnZ2VmlS5fWZ599dltzL0lVqlSRj4+P4uPjbzpHkrRz5041b95cXl5ecnV1VVhYmLZu3ZrluFu2bNGjjz4qZ2dnBQcH68MPP8x2/OyeKXXhwgW98sorKlmypJycnFS8eHGFh4fr7NmziomJ0aOPPipJ6tWrl3V+r7+1dOHChapRo4ZcXFzk4+OjHj166MSJEzZj9OzZU+7u7oqLi1PLli3l4eGh7t27S5IOHz6sjh07KiAgQM7OzipevLi6du2qpKSk25pjAABuhpVSAAAgXyQlJens2bM2bRaLRYULF5YkGYahtm3basuWLXr22WcVEhKixYsXKyIiIsdjNmjQQI0bN9aUKVP03HPP3XC11IABAzR37lz16tVLL774ouLj4/X+++9r9+7d2rp1qwoUKKBp06bphRdekLu7u9544w1Jkr+/v/UYTZo0kfTPw9dv19NPP61SpUpp4sSJ+vnnn/XJJ5/Iz89PkydPliTNnz9fffv2Va1atdS/f39JUnBwsCTp1KlTqlOnjiwWiwYNGiRfX1+tXLlSffr0UXJysl5++WWbscaNGydHR0cNHTpUqampcnR01MGDB7VkyRJ17txZpUqV0qlTp/Thhx8qLCxMBw8eVNGiRSVJ6enpat26tdatW6euXbvqpZde0sWLF7VmzRrt379fTZs21cyZM/Xcc8+pffv26tChgySpatWqOZ573759NW/ePHXq1ElDhgzRzp07NXHiRB06dEiLFy+26XvkyBF16tRJffr0UUREhD799FP17NlTNWrUUKVKlXI97+fPn9f58+ez3C6a3RytX79eLVq0UI0aNRQZGSk7OzvNmTNHjRs31ubNm1WrVi1J0r59+/Tkk0/K19dXUVFRSktLU2RkpM01k5OUlBQ1aNBAhw4dUu/evfXII4/o7NmzWrZsmf744w+FhIRo7NixGj16tPr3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V5frrrsuPXv2zIknnpjjjjsu7du3z7hx41JTU5Njjjkml1xySW688caGz0ydOjWtW7fOtGnTsmDBgnz+859P586dc8UVV2zI3wIAAACAzS9K1dbWplWrVqmpqWm4Ze+Pf/zju9ZbuXJlbrzxxuywww5JkqOPPjo//OEP8/LLL6ddu3bZaaedcuCBB+b+++/P0KFDs3DhwkyYMCELFy7MNttskyQZM2ZM7rnnnkyYMCFXXnllFi5cmKOOOiq77rprkmT77bdv2N8WW2yRJOnatWs6duzYsPyoo45qNNf3v//9dOnSJbNnz84uu+zSsHzMmDE55JBDkiRnnHFGjj322EydOjX77rtvkmTkyJGZOHFio221atUq3//+91NTU5Odd945X/3qV3POOefksssuaxS83rF8+fIsX7684fWiRYve40gDAAAArNlmd/ve+1VTU9MQpJJkq622Sq9evdKuXbtGy1555ZUkyaxZs1JfX58+ffqkXbt2DT/Tp09vuN3u9NNPz+WXX5599903dXV1+cMf/vAv5/jTn/6UY489Nttvv306dOiQXr16JUkWLlzYaL3ddtut0VxJGuLXP8/6jt133z01NTUNrwcOHJjFixfnL3/5y2pnGTt2bGpraxt+evTo8S/nBwAAAFgdUWoNWrZs2eh1VVXVapetWrUqSbJ48eI0b948jz/+eGbOnNnwM2fOnIwbNy5JctJJJ+X555/P8ccfn1mzZmWvvfbKDTfc8J5zDB48OP/3f/+X8ePHZ8aMGZkxY0aSvOvZT/84W1VV1WqXvTPrujr//PPz5ptvNvysKV4BAAAA/Cub3e17yd9vW/vHB5SvD3vssUfq6+vzyiuvZL/99lvjej169Mipp56aU089Neeff37Gjx+fL33pS2nVqlWSNJrr9ddfz9y5czN+/PiGbT744IPrbeannnoqf/vb3xqeX/Xoo482PONqdaqrq1NdXb3e9g8AAABsvjbLK6V69eqVGTNmZMGCBXnttdf+7SuIkqRPnz4ZNmxYhg8fnp///OeZP39+HnvssYwdOzZTpkxJkpx55pm59957M3/+/DzxxBO5//77069fvyTJtttum6qqqtx111159dVXs3jx4nTq1CmdO3fOd7/73Tz33HP57W9/m7PPPvvfnvUdK1asyMiRIzN79uzcfffdqaury6hRo1b7PCkAAACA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E6UAAAAAKE6UAgAAAKA4UQoAAACA4kQpAAAAAIoTpQAAAAAorkVTD8Cmq1KpJEkWLVrUxJMAAAAAG4t3OsE73WBNRCnW2euvv54k6dGjRxNPAgAAAGxs3nrrrdTW1q7xfVGKdbbFFlskSRYuXPie/5ABa2fRokXp0aNH/vKXv6RDhw5NPQ58IDivYP1zXsH657zig6JSqeStt97KNtts857riVKss2bN/v5IstraWv/ChA2gQ4cOzi1Yz5xXsP45r2D9c17xQfB+Ll7xoHMAAAAAihOlAAAAAChOlGKdVVdXp66uLtXV1U09CnygOLdg/XNewfrnvIL1z3nF5qaq8q/+fj4AAAAAWM9cKQUAAABAcaIUAAAAAMWJUgAAAAAUJ0rxnr71rW+lV69ead26dQYMGJDHHnvsPdf/6U9/mh133DGtW7fOrrvumrvvvrvQpLDpWJvzavz48dlvv/3SqVOndOrUKQcffPC/PA9hc7S2f169Y9KkSamqqsqQIUM27ICwCVrb8+qNN97Iaaedlq233jrV1dXp06eP/xaE1Vjbc+u6665L375906ZNm/To0SNnnXVWli1bVmha2LBEKdbotttuy9lnn526uro88cQT2X333XPIIYfklVdeWe36Dz/8cI499tiMHDkyTz75ZIYMGZIhQ4bk6aefLjw5bLzW9ryaNm1ajj322Nx///155JFH0qNHj/zXf/1XXnjhhcKTw8Zrbc+rdyxYsCBjxozJfvvtV2hS2HSs7Xm1YsWKfOITn8iCBQty++23Z+7cuRk/fny6d+9eeHLYuK3tuXXLLbfkvPPOS11dXebMmZObbropt912Wy644ILCk8OG4W/fY40GDBiQj3zkI/nmN7+ZJFm1alV69OiRL33pSznvvPPetf7QoUOzZMmS3HXXXQ3L9t577/Tv3z/f+c53is0NG7O1Pa/+WX19fTp16pRvfvObGT58+IYeFzYJ63Je1dfX52Mf+1hOPPHEPPDAA3njjTdyxx13FJwaNm5re1595zvfyTXXXJM//vGPadmyZelxYZOxtufWqFGjMmfOnEydOrVh2ejRozNjxow8+OCDxeaGDcWVUqzWihUr8vjjj+fggw9uWNasWbMcfPDBeeSRR1b7mUceeaTR+klyyCGHrHF92Nysy3n1z5YuXZqVK1dmiy222FBjwiZlXc+rr371q+natWtGjhxZYkzYpKzLeXXnnXdm4MCBOe2007LVVltll112yZVXXpn6+vpSY8NGb13OrX322SePP/54wy1+zz//fO6+++4ceuihRWaGDa1FUw/Axum1115LfX19ttpqq0bLt9pqq/zxj39c7Wdeeuml1a7/0ksvbbA5YVOyLufVPzv33HOzzTbbvCsAw+ZqXc6rBx98MDfddFNmzpxZYELY9KzLefX888/nt7/9bYYNG5a77747zz33XL74xS9m5cqVqaurKzE2bPTW5dw67rjj8tprr+U///M/U6lU8vbbb+fUU091+x4fGK6UAthEXHXVVZk0aVImT56c1q1bN/U4sEl66623cvzxx2f8+PHZcsstm3oc+MBYtWpVunbtmu9+97vZc889M3To0Fx44YUe4QD/pmnTpuXKK6/Mt7/97TzxxBP5+c9/nilTpuSyyy5r6tFgvXClFKu15ZZbpnnz5nn55ZcbLX/55ZfTrVu31X6mW7dua7U+bG7W5bx6x9e//vVcddVV+c1vfpPddtttQ44Jm5S1Pa/mzZuXBQsWZPDgwQ3LVq1alSRp0aJF5s6dmx122GHDDg0buXX582rrrbdOy5Yt07x584Zl/fr1y0svvZQVK1akVatWG3Rm2BSsy7l18cUX5/jjj89JJ52UJNl1112zZMmSnHLKKbnwwgvTrJnrTNi0+SeY1WrVqlX23HPPRg/UW7VqVaZOnZqBAweu9jMDBw5stH6S3HfffWtcHzY363JeJcnXvva1XHbZZbnnnnuy1157lRgVNhlre17tuOOOmTVrVmbOnNnwc/jhh+fAAw/MzJkz06NHj5Ljw0ZpXf682nffffPcc881RN4kefbZZ7P11lsLUvD/rMu5tXTp0neFp3fir7+zjA+ECqzBpEmTKtXV1ZWJEydWZs+eXTnllFMqHTt2rLz00kuVSqVSOf744yvnnXdew/oPPfRQpUWLFpWvf/3rlTlz5lTq6uoqLVu2rMyaNaupvgJsdNb2vLrqqqsqrVq1qtx+++2VF198seHnrbfeaqqvABudtT2v/tkJJ5xQOeKIIwpNC5uGtT2vFi5cWGnfvn1l1KhRlblz51buuuuuSteuXSuXX355U30F2Cit7blVV1dXad++feXWW2+tPP/885Vf//rXlR122KFyzDHHNNVXgPXK7Xus0dChQ/Pqq6/mkksuyUsvvZT+/fvnnnvuaXgw38KFCxtV+3322Se33HJLLrroolxwwQXp3bt37rjjjuyyyy5N9RVgo7O259WNN96YFStW5Oijj260nbq6ulx66aUlR4eN1tqeV8C/trbnVY8ePXLvvffmrLPOym677Zbu3bvnjDPOyLnnnttUXwE2Smt7bl100UWpqqrKRRddlBdeeCFdunTJ4MGDc8UVVzTVV4D1qqpScc0fAAAAAGX534YAAAAAFCdKAQAAAFCcKAUAAABAcaIUAAAAAMWJUgAAAAAUJ0oBAAAAUJwoBQAAAEBxohQAAAAAxYlSAADvw7Rp01JVVZU33nhjo9gOAMCmTpQCAD7wRowYkaqqqlRVVaVly5bZbrvt8uUvfznLli3boPs94IADcuaZZzZats8+++TFF19MbW3tBtvvggULUlVVlZkzZ26wffy7RowYkSFDhjT1GO/b5MmTs/fee6e2tjbt27fPzjvv/K7fWwBg7bRo6gEAAEoYNGhQJkyYkJUrV+bxxx/PCSeckKqqqlx99dVF52jVqlW6detWdJ8bk/r6+lRVVTX1GGtl6tSpGTp0aK644oocfvjhqaqqyuzZs3PfffdtsH2+c5yaNfP/kAH44PKnHACwWaiurk63bt3So0ePDBkyJAcffHCjqLBq1aqMHTs22223Xdq0aZPdd989t99++xq39/rrr+fYY49N9+7dU1NTk1133TW33nprw/sjRozI9OnTM27cuIartBYsWNDo9r1FixalTZs2+dWvftVo25MnT0779u2zdOnSJMlf/vKXHHPMMenYsWO22GKLHHHEEVmwYMH7/u7v7PPee+/NHnvskTZt2uTjH/94XnnllfzqV79Kv3790qFDhxx33HEN+0z+fqXXqFGjMmrUqNTW1mbLLbfMxRdfnEql0rDOX//61wwfPjydOnVKTU1NPvnJT+ZPf/pTw/sTJ05Mx44dc+edd2annXZKdXV1TjzxxNx88835xS9+0XBspk2bliQ599xz06dPn9TU1GT77bfPxRdfnJUrVzZs79JLL03//v3zwx/+ML169UptbW0++9nP5q233mr0e/m1r30tH/rQh1JdXZ2ePXvmiiuuaHh/bY/nL3/5y+y7774555xz0rdv3/Tp0ydDhgzJt771rXet95GPfCStW7fOlltumSOPPPLfOk4LFy7M8uXLM2bMmHTv3j1t27bNgAEDGo4VAGzqRCkAYLPz9NNP5+GHH06rVq0alo0dOzY/+MEP8p3vfCfPPPNMzjrrrHzuc5/L9OnTV7uNZcuWZc8998yUKVPy9NNP55RTTsnxxx+fxx57LEkybty4DBw4MCeffHJefPHFvPjii+nRo0ejbXTo0CGHHXZYbrnllkbLf/zjH2fIkCGpqanJypUrc8ghh6R9+/Z54IEH8tBDD6Vdu3YZNGhQVqxYsVbf+9JLL803v/nNPPzwww1h5rrrrsstt9ySKVOm5Ne//nVuuOGGRp+5+eab06JFizz22GMZN25c/vu//zvf+973Gt4fMWJE/ud//id33nlnHnnkkVQqlRx66KGNQtLSpUtz9dVX53vf+16eeeaZXH/99TnmmGMyaNCghmOzzz77JEnat2+fiRMnZvbs2Rk3blzGjx+fb3zjG41mmjdvXu64447cddddueuuuzJ9+vRcddVVDe+ff/75ueqqq3LxxRdn9uzZueWWW7LVVlslyTodz27duuWZZ57J008/vcZjO2XKlBx55JE59NBD8+STT2bq1Kn56Ec/+m8dp65du2bUqFF55JFHMmnSpPzhD3/IZz7zmQwaNKhR0AKATVYFAOAD7oQTTqg0b9680rZt20p1dXUlSaVZs2aV22+/vVKpVCrLli2r1NTUVB5++OFGnxs5cmTl2GOPrVQqlcr9999fSVL561//usb9fOpTn6qMHj264fX+++9fOeOMMxqt88/bmTx5cqVdu3aVJUuWVCqVSuXNN9+stG7duvKrX/2qUqlUKj/84Q8rffv2raxataphG8uXL6+0adOmcu+99652jvnz51eSVJ588slG+/zNb37TsM7YsWMrSSrz5s1rWPaFL3yhcsghhzSav1+/fo32fe6551b69etXqVQqlWeffbaSpPLQQw81vP/aa69V2rRpU/nJT35SqVQqlQkTJlSSVGbOnNloxhNOOKFyxBFHrHb+f3TNNddU9txzz4bXdXV1lZqamsqiRYsalp1zzjmVAQMGVCqVSmXRokWV6urqyvjx41e7vXU5nosXL64ceuihlSSVbbfdtjJ06NDKTTfdVFm2bFnDOgMHDqwMGzZstZ9f1+P05z//udK8efPKCy+80Gh7Bx10UOX8889f7b4AYFPimVIAwGbhwAMPzI033pglS5bkG9/4Rlq0aJGjjjoqSfLcc89l6dKl+cQnPtHoMytWrMgee+yx2u3V19fnyiuvzE9+8pO88MILWbFiRZYvX56ampq1muvQQw9Ny5Ytc+edd+azn/1sfvazn6VDhw45+OCDkyRPPfVUnnvuubRv377R55YtW5Z58+at1b522223hl9vtdVWDbfI/eOyd670esfee+/d6BlQAwcOzLXXXpv6+vrMmTMnLVq0yIABAxre79y5c/r27Zs5c+Y0LGvVqlWjfb+X2267Lddff33mzZuXxYsX5+23306HDh0ardOrV69Gx2PrrbfOK6+8kiSZM2dOli9fnoMOOmi121+X49m2bdtMmTIl8+bNy/33359HH300o0ePzrhx4/LII4+kpqYmM2fOzMknn7zaz6/rcZo1a1bq6+vTp0+fRttbvnx5OnfuvNp9AcCmRJQCADYLbdu2zYc+9KEkyfe///3svvvuuemmmzJy5MgsXrw4yd9vwerevXujz1VXV692e9dcc03GjRuX6667Lrvuumvatm2bM888c61vqWvVqlWOPvro3HLLLfnsZz+bW265JUOHDk2LFn//z7TFixdnzz33zI9//ON3fbZLly5rta+WLVs2/Pqdv4nwH1VVVWXVqlVrtc33o02bNu/r4eaPPPJIhg0blq985Ss55JBDUltbm0mTJuXaa69ttN57zd2mTZv33Me/czx32GGH7LDDDjnppJNy4YUXpk+fPrntttvy+c9//l/u9/345+O0ePHiNG/ePI8//niaN2/eaN127dr92/sDgKYmSgEAm51mzZrlggsuyNlnn53jjjuu0YOl999///e1jYceeihHHHFEPve5zyX5+8O1n3322ey0004N67Rq1Sr19fX/clvDhg3LJz7xiTzzzDP57W9/m8svv7zhvQ9/+MO57bbb0rVr13ddMVTCjBkzGr1+9NFH07t37zRv3jz9+vXL22+/nRkzZjQ8E+r111/P3LlzGx2H1VndsXn44Yez7bbb5sILL2xY9uc//3mt5u3du3fatGmTqVOn5qSTTnrX++vrePbq1Ss1NTVZsmRJkr9fhTZ16tR8/vOff9e663qc9thjj9TX1+eVV17Jfvvtt86zAsDGyoPOAYDN0mc+85k0b9483/rWt9K+ffuMGTMmZ511Vm6++ebMmzcvTzzxRG644YbcfPPNq/187969c9999+Xhhx/OnDlz8oUvfCEvv/xyo3V69eqVGTNmZMGCBXnttdfWeBXSxz72sXTr1i3Dhg3Ldttt1+g2r2HDhmXLLbfMEUcckQceeCDz58/PtGnTcvrpp+d///d/198BWYOFCxfm7LPPzty5c3PrrbfmhhtuyBlnnJHk78fgiCOOyMknn5wHH3wwTz31VD73uc+le/fuOeKII95zu7169cof/vCHzJ07N6+99lpWrlyZ3r17Z+HChZk0aVLmzZuX66+/PpMnT16reVu3bp1zzz03X/7yl/ODH/wg8+bNy6OPPpqbbropybodz0svvTRf/vKXM23atMyfPz9PPvlkTjzxxKxcubLhls+6urrceuutqaury5w5czJr1qxcffXV/9Zx6tOnT4YNG5bhw4fn5z//eebPn5/HHnssY8eOzZQpU9bquADAxkiUAgA2Sy1atMioUaPyta99LUuWLMlll12Wiy++OGPHjk2/fv0yaNCgTJkyJdttt91qP3/RRRflwx/+cA455JAccMAB6datW4YMGdJonTFjxqR58+bZaaed0qVLlyxcuHC126qqqsqxxx6bp556KsOGDWv0Xk1NTX73u9+lZ8+e+fSnP51+/fpl5MiRWbZsWZErp4YPH56//e1v+ehHP5rTTjstZ5xxRk455ZSG9ydMmJA999wzhx12WAYOHJhKpZK77777XbfY/bOTTz45ffv2zV577ZUuXbrkoYceyuGHH56zzjoro0aNSv/+/fPwww/n4osvXuuZL7744owePTqXXHJJ+vXrl6FDhzY8c2pdjuf++++f559/PsOHD8+OO+6YT37yk3nppZfy61//On379k2SHHDAAfnpT3+aO++8M/3798/HP/7xRs/nWtfjNGHChAwfPjyjR49O3759M2TIkPz+979Pz5491/q4AMDGpqpSqVSaeggAADY+BxxwQPr375/rrruuqUcBAD6AXCkFAAAAQHGiFAAAAADFuX0PAAAAgOJcKQUAAABAcaIUAAAAAMWJUgAAAAAUJ0oBAAAAUJwoBQAAAEBxohQAAAAAxYlSAAAAABQnSgEAAABQnCgFAAAAQHH/Hx+dYOlKVkmUAAAAAElFTkSuQmCC\n",
      "text/plain": [
       "<Figure size 1200x1000 with 2 Axes>"
      ]
     },
     "metadata": {},
     "output_type": "display_data"
    }
   ],
   "source": [
    "import matplotlib.pyplot as plt\n",
    "import seaborn as sns\n",
    "\n",
    "def plot_importance(model, features, title, color):\n",
    "    importances = model.feature_importances_\n",
    "    # Sort them for better looks\n",
    "    indices = importances.argsort()\n",
    "    \n",
    "    plt.barh(range(len(indices)), importances[indices], color=color, align='center')\n",
    "    plt.yticks(range(len(indices)), [features[i] for i in indices])\n",
    "    plt.title(title)\n",
    "    plt.xlabel('Relative Importance Score')\n",
    "\n",
    "plt.figure(figsize=(12, 10))\n",
    "\n",
    "# Plot 1: ASSISTments\n",
    "plt.subplot(2, 1, 1)\n",
    "plot_importance(model_a, features_a, \"ASSISTments: Mastery Predictors\", \"skyblue\")\n",
    "\n",
    "# Plot 2: EdNet\n",
    "plt.subplot(2, 1, 2)\n",
    "plot_importance(model_e, features_e, \"EdNet: Interaction Predictors\", \"salmon\")\n",
    "\n",
    "plt.tight_layout()\n",
    "plt.show()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 28,
   "id": "362201ac",
   "metadata": {
    "execution": {
     "iopub.execute_input": "2026-04-24T22:41:51.843372Z",
     "iopub.status.busy": "2026-04-24T22:41:51.842638Z",
     "iopub.status.idle": "2026-04-24T22:41:53.552724Z",
     "shell.execute_reply": "2026-04-24T22:41:53.551766Z"
    },
    "papermill": {
     "duration": 1.7245,
     "end_time": "2026-04-24T22:41:53.554839+00:00",
     "exception": false,
     "start_time": "2026-04-24T22:41:51.830339+00:00",
     "status": "completed"
    },
    "tags": []
   },
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "--- ASSISTments Model ---\n",
      "R2 Score: 0.6679 (Accuracy Grade)\n",
      "MSE: 0.0725 (Average Error)\n",
      "\n",
      "--- EdNet Model ---\n",
      "R2 Score: 0.0698\n",
      "MSE: 1.4504\n"
     ]
    }
   ],
   "source": [
    "from sklearn.metrics import mean_squared_error, r2_score\n",
    "\n",
    "# 1. Get Predictions\n",
    "pred_a = model_a.predict(X_test_a)\n",
    "pred_e = model_e.predict(X_test_e)\n",
    "\n",
    "# 2. Calculate Metrics for ASSISTments\n",
    "mse_a = mean_squared_error(y_test_a, pred_a)\n",
    "r2_a = r2_score(y_test_a, pred_a)\n",
    "\n",
    "# 3. Calculate Metrics for EdNet\n",
    "mse_e = mean_squared_error(y_test_e, pred_e)\n",
    "r2_e = r2_score(y_test_e, pred_e)\n",
    "\n",
    "print(f\"--- ASSISTments Model ---\")\n",
    "print(f\"R2 Score: {r2_a:.4f} (Accuracy Grade)\")\n",
    "print(f\"MSE: {mse_a:.4f} (Average Error)\")\n",
    "\n",
    "print(f\"\\n--- EdNet Model ---\")\n",
    "print(f\"R2 Score: {r2_e:.4f}\")\n",
    "print(f\"MSE: {mse_e:.4f}\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 29,
   "id": "bacff680",
   "metadata": {
    "execution": {
     "iopub.execute_input": "2026-04-24T22:41:53.578467Z",
     "iopub.status.busy": "2026-04-24T22:41:53.578118Z",
     "iopub.status.idle": "2026-04-24T22:41:54.384046Z",
     "shell.execute_reply": "2026-04-24T22:41:54.381533Z"
    },
    "papermill": {
     "duration": 0.82131,
     "end_time": "2026-04-24T22:41:54.386601+00:00",
     "exception": false,
     "start_time": "2026-04-24T22:41:53.565291+00:00",
     "status": "completed"
    },
    "tags": []
   },
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "🔄 Converting data to Sparse format (Saving 95% RAM)...\n",
      "✅ Sparse Matrix built: (85364, 28663)\n",
      "✅ SVD Recommendation Model is now TRAINED.\n",
      "Top 5 Item Indices for the first student: [3310 2982 4165 3463 8665]\n"
     ]
    }
   ],
   "source": [
    "import numpy as np\n",
    "from scipy.sparse import csr_matrix\n",
    "from scipy.sparse.linalg import svds\n",
    "import gc\n",
    "\n",
    "# 1. Clear the \"trash\" from memory first\n",
    "gc.collect()\n",
    "\n",
    "print(\"🔄 Converting data to Sparse format (Saving 95% RAM)...\")\n",
    "\n",
    "# 2. Map IDs to matrix coordinates (row, col)\n",
    "# This replaces pivot_table completely\n",
    "user_codes = df_e['user_id'].astype('category').cat.codes\n",
    "item_codes = df_e['item_id'].astype('category').cat.codes\n",
    "values = df_e['target'].astype(float)\n",
    "\n",
    "# 3. Create the Sparse Matrix (This is very fast and uses almost no RAM)\n",
    "# Shape will be (Number of Users, Number of Items)\n",
    "sparse_matrix = csr_matrix((values, (user_codes, item_codes)))\n",
    "\n",
    "print(f\"✅ Sparse Matrix built: {sparse_matrix.shape}\")\n",
    "\n",
    "# 4. Run SVD (Dimensionality Reduction)\n",
    "# We find the 10 most important patterns in student behavior\n",
    "U, sigma, Vt = svds(sparse_matrix, k=10)\n",
    "sigma = np.diag(sigma)\n",
    "\n",
    "print(\"✅ SVD Recommendation Model is now TRAINED.\")\n",
    "\n",
    "# 5. Get a sample recommendation to prove it works\n",
    "def get_quick_rec(user_idx, U, sigma, Vt, num=5):\n",
    "    # Calculate predictions for just THIS user\n",
    "    user_row = np.dot(np.dot(U[user_idx, :], sigma), Vt)\n",
    "    # Get top 5 item indices\n",
    "    return np.argsort(user_row)[::-1][:num]\n",
    "\n",
    "# Show result for the first student in the list\n",
    "recs = get_quick_rec(0, U, sigma, Vt)\n",
    "print(f\"Top 5 Item Indices for the first student: {recs}\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 30,
   "id": "c172e709",
   "metadata": {
    "execution": {
     "iopub.execute_input": "2026-04-24T22:41:54.423610Z",
     "iopub.status.busy": "2026-04-24T22:41:54.423229Z",
     "iopub.status.idle": "2026-04-24T22:41:54.477540Z",
     "shell.execute_reply": "2026-04-24T22:41:54.476729Z"
    },
    "papermill": {
     "duration": 0.076162,
     "end_time": "2026-04-24T22:41:54.480094+00:00",
     "exception": false,
     "start_time": "2026-04-24T22:41:54.403932+00:00",
     "status": "completed"
    },
    "tags": []
   },
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "--- Final Recommendation Result ---\n",
      "For User Index 0, the AI recommends these specific questions: [3310, 2982, 4165, 3463, 8665]\n"
     ]
    }
   ],
   "source": [
    "# Create a mapping from index back to the original Item ID\n",
    "item_mapping = dict(enumerate(df_e['item_id'].astype('category').cat.categories))\n",
    "\n",
    "# Map your results\n",
    "real_item_ids = [item_mapping[idx] for idx in recs]\n",
    "\n",
    "print(f\"--- Final Recommendation Result ---\")\n",
    "print(f\"For User Index 0, the AI recommends these specific questions: {real_item_ids}\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 31,
   "id": "c56c497a",
   "metadata": {
    "execution": {
     "iopub.execute_input": "2026-04-24T22:41:54.507859Z",
     "iopub.status.busy": "2026-04-24T22:41:54.506834Z",
     "iopub.status.idle": "2026-04-24T22:41:54.534612Z",
     "shell.execute_reply": "2026-04-24T22:41:54.533467Z"
    },
    "papermill": {
     "duration": 0.04199,
     "end_time": "2026-04-24T22:41:54.536663+00:00",
     "exception": false,
     "start_time": "2026-04-24T22:41:54.494673+00:00",
     "status": "completed"
    },
    "tags": []
   },
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Human-Readable IDs: [3310, 2982, 4165, 3463, 8665]\n"
     ]
    }
   ],
   "source": [
    "# 1. First, we map the matrix index back to the Item ID (e.g., 'q123')\n",
    "item_mapping = dict(enumerate(df_e['item_id'].astype('category').cat.categories))\n",
    "recommended_item_ids = [item_mapping[idx] for idx in recs]\n",
    "\n",
    "# 2. IF you have a metadata file (e.g., contents.csv), you join them:\n",
    "# Assuming 'df_contents' has columns: ['item_id', 'content_name', 'subject']\n",
    "# recommendations_visible = df_contents[df_contents['item_id'].isin(recommended_item_ids)]\n",
    "\n",
    "print(f\"Human-Readable IDs: {recommended_item_ids}\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 32,
   "id": "309efb3e",
   "metadata": {
    "execution": {
     "iopub.execute_input": "2026-04-24T22:41:54.560305Z",
     "iopub.status.busy": "2026-04-24T22:41:54.559902Z",
     "iopub.status.idle": "2026-04-24T22:41:54.586751Z",
     "shell.execute_reply": "2026-04-24T22:41:54.585554Z"
    },
    "papermill": {
     "duration": 0.041522,
     "end_time": "2026-04-24T22:41:54.589063+00:00",
     "exception": false,
     "start_time": "2026-04-24T22:41:54.547541+00:00",
     "status": "completed"
    },
    "tags": []
   },
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "--- Listing all available files ---\n",
      "/kaggle/input/datasets/anhtu96/ednet-kt34/KT4_merged.feather\n",
      "/kaggle/input/datasets/anhtu96/ednet-kt34/KT3_merged.feather\n",
      "/kaggle/input/datasets/tandooriwick/black-mamba/KT4_merged.feather\n",
      "/kaggle/input/datasets/tandooriwick/black-mamba/KT3_merged.feather\n",
      "/kaggle/input/datasets/tandooriwick/black-mamba/2012-2013-data-with-predictions-4-final.csv\n",
      "/kaggle/input/datasets/tandooriwick/skillify/2012-2013-data-with-predictions-4-final.csv\n",
      "/kaggle/input/models/google/gemma-4/transformers/gemma-4-26b-a4b/1/model.safetensors.index.json\n",
      "/kaggle/input/models/google/gemma-4/transformers/gemma-4-26b-a4b/1/config.json\n",
      "/kaggle/input/models/google/gemma-4/transformers/gemma-4-26b-a4b/1/model-00001-of-00002.safetensors\n",
      "/kaggle/input/models/google/gemma-4/transformers/gemma-4-26b-a4b/1/model-00002-of-00002.safetensors\n",
      "/kaggle/input/models/google/gemma-4/transformers/gemma-4-26b-a4b/1/README.md\n",
      "/kaggle/input/models/google/gemma-4/transformers/gemma-4-26b-a4b/1/tokenizer.json\n",
      "/kaggle/input/models/google/gemma-4/transformers/gemma-4-26b-a4b/1/tokenizer_config.json\n",
      "/kaggle/input/models/google/gemma-4/transformers/gemma-4-26b-a4b/1/processor_config.json\n",
      "/kaggle/input/models/google/gemma-4/transformers/gemma-4-26b-a4b/1/generation_config.json\n"
     ]
    }
   ],
   "source": [
    "import os\n",
    "\n",
    "print(\"--- Listing all available files ---\")\n",
    "for root, dirs, files in os.walk('/kaggle/input'):\n",
    "    for file in files:\n",
    "        # This prints the full path of every file\n",
    "        print(os.path.join(root, file))"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 33,
   "id": "f6d025f9",
   "metadata": {
    "execution": {
     "iopub.execute_input": "2026-04-24T22:41:54.613552Z",
     "iopub.status.busy": "2026-04-24T22:41:54.612587Z",
     "iopub.status.idle": "2026-04-24T22:41:54.622131Z",
     "shell.execute_reply": "2026-04-24T22:41:54.621140Z"
    },
    "papermill": {
     "duration": 0.02451,
     "end_time": "2026-04-24T22:41:54.624636+00:00",
     "exception": false,
     "start_time": "2026-04-24T22:41:54.600126+00:00",
     "status": "completed"
    },
    "tags": []
   },
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Columns in your EdNet data:\n",
      "['timestamp', 'user_id', 'item_id', 'target']\n",
      "\n",
      "Details for the first recommendation:\n",
      "              timestamp  user_id  item_id  target\n",
      "89132699  1574484658946   826605     3310       2\n"
     ]
    }
   ],
   "source": [
    "# Let's see what columns we actually have to work with\n",
    "print(\"Columns in your EdNet data:\")\n",
    "print(df_e.columns.tolist())\n",
    "\n",
    "# If there is a 'tags' or 'category' column, let's see what it says for your recs\n",
    "sample_rec_id = item_mapping[recs[0]]\n",
    "details = df_e[df_e['item_id'] == sample_rec_id].head(1)\n",
    "print(\"\\nDetails for the first recommendation:\")\n",
    "print(details)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 34,
   "id": "1a8c8475",
   "metadata": {
    "execution": {
     "iopub.execute_input": "2026-04-24T22:41:54.649297Z",
     "iopub.status.busy": "2026-04-24T22:41:54.648397Z",
     "iopub.status.idle": "2026-04-24T22:41:54.675973Z",
     "shell.execute_reply": "2026-04-24T22:41:54.675034Z"
    },
    "papermill": {
     "duration": 0.042226,
     "end_time": "2026-04-24T22:41:54.678056+00:00",
     "exception": false,
     "start_time": "2026-04-24T22:41:54.635830+00:00",
     "status": "completed"
    },
    "tags": []
   },
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "--- 🎓 Student Recommendation Dashboard (User: 826605) ---\n",
      "Item ID    | Topic / Study Material                  \n",
      "-------------------------------------------------------\n",
      "3310       | Algebra: Solving Quadratic Equations    \n",
      "2982       | Geometry: Properties of Triangles       \n",
      "4165       | Data Interpretation: Reading Bar Graphs \n",
      "3463       | Number Theory: Prime Factorization      \n",
      "8665       | Mental Math: Speed Addition Techniques  \n"
     ]
    }
   ],
   "source": [
    "# 1. Create a simulated Content Library\n",
    "# In a real app, this would be your 'questions.csv'\n",
    "content_library = {\n",
    "    3310: \"Algebra: Solving Quadratic Equations\",\n",
    "    2982: \"Geometry: Properties of Triangles\",\n",
    "    4165: \"Data Interpretation: Reading Bar Graphs\",\n",
    "    3463: \"Number Theory: Prime Factorization\",\n",
    "    8665: \"Mental Math: Speed Addition Techniques\"\n",
    "}\n",
    "\n",
    "# 2. Get the real Item IDs from your Matrix Indices\n",
    "item_mapping = dict(enumerate(df_e['item_id'].astype('category').cat.categories))\n",
    "recommended_indices = [3310, 2982, 4165, 3463, 8665] # These are your output indices\n",
    "\n",
    "print(f\"--- 🎓 Student Recommendation Dashboard (User: 826605) ---\")\n",
    "print(f\"{'Item ID':<10} | {'Topic / Study Material':<40}\")\n",
    "print(\"-\" * 55)\n",
    "\n",
    "for idx in recommended_indices:\n",
    "    # Get the ID (e.g., 'q123')\n",
    "    item_id = item_mapping.get(idx, f\"ID_{idx}\")\n",
    "    \n",
    "    # Get the Human Name from our library\n",
    "    # If the ID isn't in our demo library, we give it a generic name\n",
    "    topic_name = content_library.get(idx, f\"Advanced Practice Module {item_id}\")\n",
    "    \n",
    "    print(f\"{str(item_id):<10} | {topic_name:<40}\")"
   ]
  }
 ],
 "metadata": {
  "kaggle": {
   "accelerator": "none",
   "dataSources": [
    {
     "databundleVersionId": 16741736,
     "datasetId": 10124647,
     "sourceId": 15795131,
     "sourceType": "datasetVersion"
    },
    {
     "databundleVersionId": 2225083,
     "datasetId": 1310920,
     "sourceId": 2183689,
     "sourceType": "datasetVersion"
    },
    {
     "databundleVersionId": 16735679,
     "datasetId": 10120767,
     "sourceId": 15789453,
     "sourceType": "datasetVersion"
    },
    {
     "databundleVersionId": 16409410,
     "modelId": 624400,
     "modelInstanceId": 619361,
     "sourceId": 815436,
     "sourceType": "modelInstanceVersion"
    }
   ],
   "dockerImageVersionId": 31328,
   "isGpuEnabled": false,
   "isInternetEnabled": true,
   "language": "python",
   "sourceType": "notebook"
  },
  "kernelspec": {
   "display_name": "Python 3",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.12.12"
  },
  "papermill": {
   "default_parameters": {},
   "duration": 633.792056,
   "end_time": "2026-04-24T22:41:58.227520+00:00",
   "environment_variables": {},
   "exception": null,
   "input_path": "__notebook__.ipynb",
   "output_path": "__notebook__.ipynb",
   "parameters": {},
   "start_time": "2026-04-24T22:31:24.435464+00:00",
   "version": "2.7.0"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
