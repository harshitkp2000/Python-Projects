-- CreateTable
CREATE TABLE "FileRecord" (
    "id" SERIAL NOT NULL,
    "name" TEXT NOT NULL,
    "email" TEXT NOT NULL,
    "age" INTEGER NOT NULL,

    CONSTRAINT "FileRecord_pkey" PRIMARY KEY ("id")
);
